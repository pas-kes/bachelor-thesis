    # qlbench: setup steps

What I do once so that qlbench runs, in this order. What the scripts do is in `README.md`. `ssh qlbench-admin` is my own account on the PC, `ssh qlbench` the account `bench`.

## 1. Root steps on the PC

`ssh qlbench-admin`, then `bench-cpu` gets a third command, `drop-caches`, which empties the page cache before every round:

```bash
sudo tee /usr/local/sbin/bench-cpu <<'EOF'
#!/bin/sh
# Boost and SMT off for a measurement (quiet) or on again (normal), and
# empty the page cache before a round (drop-caches).
set -e
case "$1" in
  quiet)       echo 0 > /sys/devices/system/cpu/cpufreq/boost
               echo off > /sys/devices/system/cpu/smt/control ;;
  normal)      echo 1 > /sys/devices/system/cpu/cpufreq/boost
               echo on > /sys/devices/system/cpu/smt/control ;;
  drop-caches) sync; echo 3 > /proc/sys/vm/drop_caches ;;
  *)           echo "usage: bench-cpu quiet|normal|drop-caches" >&2; exit 2 ;;
esac
EOF
echo "bench ALL=(root) NOPASSWD: /usr/sbin/poweroff, /usr/local/sbin/bench-cpu quiet, /usr/local/sbin/bench-cpu normal, /usr/local/sbin/bench-cpu drop-caches" | sudo tee /etc/sudoers.d/bench
sudo chmod 440 /etc/sudoers.d/bench && sudo visudo -cf /etc/sudoers.d/bench
```

The system services and the SSH sessions only on the first core cluster (CPUs 0 to 5), so that they do not run next to the measurements on CPUs 6, 8 and 10. The session limit counts for new logins, `ssh qlbench grep Cpus_allowed_list /proc/self/status` then shows no CPU above 5. I do not limit `user.slice`, because the containers of the rootless Docker are in it. `pipx` is for the `qlever` tool, `qlever benchmark-queries` needs `jq` to count the results:

```bash
sudo systemctl set-property system.slice AllowedCPUs=0-5
sudo mkdir -p /etc/systemd/system/session-.scope.d
printf '[Scope]\nAllowedCPUs=0-5\n' | sudo tee /etc/systemd/system/session-.scope.d/cpus.conf
sudo systemctl daemon-reload
sudo apt install -y pipx jq
```

Check as `bench`: `ssh qlbench sudo /usr/local/sbin/bench-cpu drop-caches && echo ok` must print `ok` without asking for a password.

## 2. As bench on the PC

`ssh qlbench`. The `qlever` tool, and the Docker daemon (with the port forwarding of rootless Docker) on the first cluster too:

```bash
pipx install qlever && pipx ensurepath
mkdir -p ~/.config/systemd/user/docker.service.d
printf '[Service]\nAllowedCPUs=0-5\n' > ~/.config/systemd/user/docker.service.d/cpus.conf
systemctl --user daemon-reload && systemctl --user restart docker
```

A deploy key, so that the PC can clone this repo and push the results, and nothing else:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/thesis_deploy -N "" -C qlbench-deploy
printf 'Host github.com\n  IdentityFile ~/.ssh/thesis_deploy\n  IdentitiesOnly yes\n' >> ~/.ssh/config
cat ~/.ssh/thesis_deploy.pub
```

The public key goes to GitHub, repo `pas-kes/bachelor-thesis`, Settings, Deploy keys, Add deploy key, with "Allow write access". Then `ssh -T git@github.com` must greet with the name of the repo.

## 3. Scripts into the repo, clone on the PC

On the Mac I commit `benchmarks/scripts/qlbench/` and push master. Then on the PC as `bench`:

```bash
git clone git@github.com:pas-kes/bachelor-thesis.git ~/qlbench/thesis
```

Later changes of the scripts reach the PC with `git -C ~/qlbench/thesis pull`, then `systemctl --user restart qlbench-worker` so that the worker uses them (best when `ls ~/qlbench/running` is empty, a restart stops a running job and it starts again from the beginning).

## 4. Keys for Home Assistant and the upload

On the Mac, two keys. Each may only run one script on the PC:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/qlbench_upload -N "" -C mac-upload
ssh-keygen -t ed25519 -f ~/qlbench_ha -N "" -C home-assistant
printf '\nHost qlbench-upload\n  HostName qlbench\n  User bench\n  IdentityFile ~/.ssh/qlbench_upload\n  IdentitiesOnly yes\n' >> ~/.ssh/config
```

On the PC as `bench`, in `~/.ssh/authorized_keys` one line per key, with the content of `~/qlbench_ha.pub` and `~/.ssh/qlbench_upload.pub` of the Mac in place of `ssh-ed25519 AAAA...`:

```
command="/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-enqueue",restrict ssh-ed25519 AAAA... home-assistant
command="/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-upload",restrict ssh-ed25519 AAAA... mac-upload
```

`restrict` turns off shell, port forwarding and the rest, `command` is the only thing the key can run.

## 5. Home Assistant

In the router a fixed address for the PC (192.168.86.250, the address of `enp24s0`), the HA configuration uses it.

The private key `~/qlbench_ha` from the Mac goes to `.ssh/qlbench_ha` in the config folder of HA (File editor or Samba add-on), then I delete it on the Mac. In the Terminal add-on the config folder is `/homeassistant` (in HA itself `/config`):

```bash
chmod 600 /homeassistant/.ssh/qlbench_ha
ssh-keyscan 192.168.86.250 > /homeassistant/.ssh/known_hosts
```

`homeassistant.yaml` is a package: it goes to `packages/qlbench.yaml` in the config folder (`/homeassistant/packages/qlbench.yaml` in the Terminal add-on), and `configuration.yaml` only includes it (if `homeassistant:` is already there, `packages:` goes under it):

```yaml
homeassistant:
  packages:
    qlbench: !include packages/qlbench.yaml
```

Then restart HA. HA merges the package with the rest of the configuration, also with `script: !include scripts.yaml` and `automation: !include automations.yaml`. Test in the developer tools, Actions, `shell_command.qlbench_enqueue` with the data `job: status` and "Return response": the answer must be the (empty) queue, return code 0. The form of the card (New job) offers the branches of my fork in `input_select.qlbench_target` and `input_select.qlbench_base`, which the automation `qlbench: branch list` fills from the GitHub API (at the start of HA, every 30 minutes and with Refresh). If the list stays at `master`, its trace shows the error of `shell_command.qlbench_branches`.

## 5a. Status card in Home Assistant

The PC sends the state of the queue to a webhook of HA, the sensor `sensor.qlbench` keeps it, also while the PC is off. The id of the webhook works like a password, so it is not in the repo. A random id, made on the Mac:

```bash
openssl rand -hex 16
```

In `secrets.yaml` of HA (same folder as `configuration.yaml`):

```
qlbench_webhook_id: 04f43d93a20eed4c011935c2e55f1a53
```

On the PC as `bench`, the URL of the webhook with the address under which I open HA in the browser (mine runs on port 80, the default would be :8123):

```bash
echo 'http://192.168.86.198/api/webhook/<the id>' > ~/qlbench/ha-webhook && chmod 600 ~/qlbench/ha-webhook
```

After a restart of HA the card: open a dashboard, Edit, Add card, Manual, and paste the content of `homeassistant-card.yaml`. Refresh asks the PC for its state, that only works while it is on.

## 6. Datasets

On the Mac, once per dataset (dblp-medium is 27 GB, that takes a while):

```bash
benchmarks/scripts/qlbench/qlbench-data dblp-part
benchmarks/scripts/qlbench/qlbench-data dblp-medium
benchmarks/scripts/qlbench/qlbench-data olympics
```

`scientists` is already on the PC.

## 7. Turn on the worker

Only after the first tests, because from then on the PC powers off as soon as the queue was empty for 10 minutes. As `bench`:

```bash
cp ~/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker.service ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now qlbench-worker
```

The first real job is master against master on dblp-medium (form in HA: targets `master`, layouts legacy and split, dataset dblp-medium). The ratios must be close to 1.00, the spread shows the noise of the machine.
