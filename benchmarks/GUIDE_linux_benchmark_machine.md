# Linux benchmark machine (Debian 13 next to Windows)

I want to run the GCC micro benchmarks and Sparqloscope on a real Linux machine instead of Docker on my Mac: no VM, nothing of macOS in the background, and x86_64 like the CI runner. For this I use my desktop PC (Ryzen 5 2600, 16 GB). It keeps its Windows, Debian 13 comes next to it and is the default in GRUB. The PC is off most of the time. My Raspberry Pi with Home Assistant OS wakes it with Wake-on-LAN, and the scripts reach both over Tailscale.

The flow of a run later: the script presses the Wake-on-LAN button in Home Assistant, waits until SSH answers, copies the sources with rsync, builds and measures on the PC, fetches the results and turns the PC off again.

The machine has two accounts. My own account has sudo and is only for the setup and for updates. The scripts log in as `bench`, which has no sudo and is in neither the group `docker` nor `disk`, so it cannot read or change the Windows partition. It may only run two commands as root, `poweroff` and a small script for boost and SMT.

I keep Docker for the builds and measurements, but rootless, so the Docker daemon runs as `bench` and a container has no more rights than `bench` itself. Docker in the group `docker` would be as good as root, `docker run -v /dev:/dev --privileged` can mount every partition. On Linux, Docker needs no VM, a container is a normal process with its own namespaces, so it costs no CPU time. Docker gives me the same toolchain as on the Mac (GCC 13 on Ubuntu 24.04 with the flags of the QLever Dockerfile, Debian 13 itself has GCC 14), and the scripts (`gccbench`, `qlever_ab.py --container`, `calibrate`) run without changes.

## 1. Preparation in Windows

- Back up what is important.
- Check that Windows boots with UEFI: `msinfo32`, "BIOS Mode" must be "UEFI".
- If BitLocker is on, note the recovery key. After changes to the boot loader Windows sometimes asks for it.
- Turn off fast startup, as administrator: `powercfg /h off`. Otherwise the Windows partition stays locked and Wake-on-LAN often does not work.
- Make room. A second SSD only for Linux is the cleanest. Otherwise shrink the Windows volume in `diskmgmt.msc`. I plan about 250 GB: the dblp-medium index, Docker images and several build dirs of about 20 GB each.
- Note the MAC address of the wired network card: `getmac /v`. Wake-on-LAN only works over the cable, not over WLAN.

## 2. USB stick

- Download the netinst image for amd64 from debian.org (Debian 13 "trixie").
- Write it to a stick of at least 1 GB with balenaEtcher or Rufus.

## 3. BIOS / UEFI

- Wake-on-LAN on (often called "Power On By PCI-E" or "Wake on LAN").
- ErP / deep sleep off, otherwise the network card has no power when the PC is off.
- AMD Cool'n'Quiet on (sometimes "AMD CPU P-States") and the CPU ratio on Auto, without an OC profile. Otherwise the BIOS gives Linux no P-states, no cpufreq driver loads, and there is neither a governor nor a switch for boost.
- Secure Boot can stay on, Debian boots with a signed shim.
- Boot from the stick (boot menu with F12, F11 or F8, depending on the board).

## 4. Installation

- Language and keyboard as I like, hostname `qlbench`.
- Root password: leave it empty. Then the user that the installer creates gets sudo. This is my own account, `bench` comes later.
- Partitioning: "Manual".
  - The free space (or the second SSD): new partition, ext4, mount point `/`.
  - The existing EFI partition (FAT32, 100 to 500 MB): "Use as: EFI System Partition". It must not be formatted, otherwise Windows does not boot anymore. With a second SSD the installer may create its own EFI partition there.
  - Do not touch the Windows partition.
  - No swap partition, I create a swap file later.
- Software selection: remove "Debian desktop environment" and "GNOME", keep only "SSH server" and "standard system utilities".
- Install GRUB to the EFI partition (the default).

If a root password was set anyway, there is no sudo and my user is not in the group `sudo`. Then once as root, `su -` with the dash, otherwise `/usr/sbin` is not in the PATH and the shell does not find `usermod`:

```bash
su -
apt install -y sudo && usermod -aG sudo <me>
```

The group only counts in a new login, so log out and in again. `groups` must then show `sudo`.

## 5. First start: SSH from the Mac

On the PC once `ip -4 addr` to see its address, then from the Mac:

```bash
ssh-copy-id <me>@<address>
```

After that I log in with my key. Then I turn off login with passwords:

```bash
echo "PasswordAuthentication no" | sudo tee /etc/ssh/sshd_config.d/no-password.conf && sudo systemctl restart ssh
```

## 6. GRUB: Debian as default, Windows in the menu

In `/etc/default/grub`:

```
GRUB_DEFAULT=saved
GRUB_TIMEOUT=5
GRUB_DISABLE_OS_PROBER=false
```

```bash
sudo apt install -y os-prober && sudo update-grub && sudo grub-set-default 0
```

Then Windows is in the menu and without input Debian starts, which matters for the wake up. `GRUB_DEFAULT=saved` is needed so that I can start Windows once remotely:

```bash
grep -o "menuentry '[^']*'" /boot/grub/grub.cfg
sudo grub-reboot "Windows Boot Manager (on /dev/nvme0n1p1)" && sudo reboot
```

The exact name of the entry comes from the first command. After that one start of Windows the PC boots Debian again.

Windows updates sometimes put Windows first in the UEFI boot order. `sudo efibootmgr` shows it, `debian` must be first.

Windows keeps the hardware clock in local time, Linux in UTC. So that the clock does not jump between the two:

```bash
sudo timedatectl set-local-rtc 1
```

## 7. Wake-on-LAN in Debian

The server install uses ifupdown, so I turn on Wake-on-LAN with a link file of systemd. This file replaces the default `/usr/lib/systemd/network/99-default.link` for this card, so it needs the lines of the default file for the name and the MAC, otherwise the interface may get another name and `/etc/network/interfaces`, which uses the name, has no network after the reboot. First the default file and the current name of the interface:

```bash
cat /usr/lib/systemd/network/99-default.link
ip link
```

Then `/etc/systemd/network/50-wol.link`, with the MAC of the wired card and the three policy lines exactly as in the default file (in Debian 13 they look like this):

```
[Match]
MACAddress=aa:bb:cc:dd:ee:ff

[Link]
NamePolicy=keep kernel database onboard slot path
AlternativeNamesPolicy=database onboard slot path
MACAddressPolicy=persistent
WakeOnLan=magic
```

```bash
sudo apt install -y ethtool && sudo update-initramfs -u && sudo reboot
ip link
sudo ethtool <interface> | grep Wake-on
```

After the reboot `ip link` must show the same name as before, and the last line must show `Wake-on: g`.

## 8. Software for the benchmarks

With my own account:

```bash
sudo apt update && sudo apt full-upgrade -y
sudo apt install -y rsync git linux-cpupower linux-perf
sudo apt install -y docker.io rootlesskit uidmap slirp4netns dbus-user-session
sudo systemctl disable --now docker.service docker.socket
curl -fsSL https://tailscale.com/install.sh | sh && sudo tailscale up
```

- `docker.io` brings the rootless setup script along, the normal Docker daemon that runs as root I turn off, nobody uses it.
- `linux-perf` for `perf stat`: instructions, cycles and branch misses per measurement, which Docker on the Mac cannot give me. So that `bench` may read the counters of its own processes without root: `echo 'kernel.perf_event_paranoid = 1' | sudo tee /etc/sysctl.d/90-perf.conf && sudo sysctl --system`.
- In the Tailscale admin console I name the machine `qlbench`, then MagicDNS finds it as `qlbench` from everywhere.

Swap file of 8 GB, for the index build of the larger data sets:

```bash
sudo fallocate -l 8G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
echo "/swapfile none swap sw 0 0" | sudo tee -a /etc/fstab
```

## 9. The account `bench`

Still with my own account. The account, my key from the Mac for it, and linger, so that its systemd user instance and with it the rootless Docker daemon keep running without an open login:

```bash
sudo adduser --disabled-password --gecos "" bench
sudo install -d -m 700 -o bench -g bench /home/bench/.ssh
sudo install -m 600 -o bench -g bench ~/.ssh/authorized_keys /home/bench/.ssh/authorized_keys
sudo loginctl enable-linger bench
```

By default systemd gives a user only some of the cgroup controllers. Without `cpuset` and `io` rootless Docker ignores `--cpuset-cpus` or stops with an error, and then the measurements are not pinned to fixed cores:

```bash
sudo mkdir -p /etc/systemd/system/user@.service.d
printf '[Service]\nDelegate=cpu cpuset io memory pids\n' | sudo tee /etc/systemd/system/user@.service.d/delegate.conf
sudo systemctl daemon-reload && sudo systemctl restart user@$(id -u bench).service
```

The commands that `bench` may run as root. The script belongs to root and `bench` cannot change it, otherwise the sudoers line would give it full root:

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
sudo chmod 755 /usr/local/sbin/bench-cpu
echo "bench ALL=(root) NOPASSWD: /usr/sbin/poweroff, /usr/local/sbin/bench-cpu quiet, /usr/local/sbin/bench-cpu normal, /usr/local/sbin/bench-cpu drop-caches" | sudo tee /etc/sudoers.d/bench
sudo chmod 440 /etc/sudoers.d/bench && sudo visudo -cf /etc/sudoers.d/bench
```

Then as `bench` (`sudo -iu bench`, or `ssh bench@qlbench` from the Mac) the rootless Docker. Debian puts the two scripts of the package `docker.io` for it not into the PATH but into its own directory (`/usr/share/docker.io/contrib`), and the setup script looks for `dockerd-rootless.sh` in the PATH, so I add that directory for the call. The setup writes the full path into the systemd unit, later the PATH does not matter anymore:

```bash
dir=$(dirname "$(dpkg -L docker.io | grep rootless-setuptool)")
PATH="$dir:$PATH" dockerd-rootless-setuptool.sh install
```

The script starts the daemon and then stops with `.../contrib/docker: not found`, because it looks for the `docker` command in the same directory and Debian has it in `/usr/bin`. The daemon runs anyway, only the last two steps of the script are missing, enabling the service and the context:

```bash
systemctl --user enable docker.service
docker context create rootless --docker host=unix:///run/user/$(id -u)/docker.sock && docker context use rootless
docker version
cat /sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/cgroup.controllers
docker run --rm --cpuset-cpus 1-4 --memory 1g ubuntu:24.04 nproc
```

`docker context use rootless` is stored in `~/.docker/config.json`, so it also counts for commands over SSH without a login shell, where `DOCKER_HOST` from `.bashrc` would be missing. `docker version` must show a server, the controllers must contain `cpuset`, and the last command must print 4 without an error.

At the end I check that `bench` cannot reach the Windows partition (its name comes from `lsblk -f`, the partition with `ntfs`), both commands must end with "Permission denied":

```bash
groups
head -c 1 /dev/nvme0n1p3
docker run --rm --privileged -v /dev:/dev ubuntu:24.04 head -c 1 /dev/nvme0n1p3
```

`groups` must show neither `sudo`, `docker` nor `disk`. `--privileged` in rootless Docker only gives the rights of `bench`, so `gccbench --perf`, which needs it for `perf record`, still works.

On the Mac in `~/.ssh/config`, so that the scripts use `bench` and I reach my own account under a second name:

```
Host qlbench
  User bench

Host qlbench-admin
  HostName qlbench
  User <me>
```

## 10. Quiet machine for measurements

Again with my own account (`exit` from `sudo -iu bench`), `bench` has no password and `sudo` would ask for one. CPU governor on `performance`, also after a restart:

```bash
sudo tee /etc/systemd/system/cpu-performance.service <<'EOF'
[Unit]
Description=CPU governor performance

[Service]
Type=oneshot
ExecStart=/usr/bin/cpupower frequency-set -g performance

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl enable --now cpu-performance.service
```

Background jobs that could start during a measurement:

```bash
systemctl list-timers
sudo systemctl disable --now apt-daily.timer apt-daily-upgrade.timer
```

I update by hand instead (`ssh qlbench-admin`, then `sudo apt update && sudo apt full-upgrade`), not in the middle of a run.

The Ryzen 5 2600 is Zen+ and has no CPPC, so it uses the driver `acpi-cpufreq` and not `amd-pstate`. `ls /sys/devices/system/cpu/cpufreq/` must show `boost` and one `policy` per CPU. If the directory is empty, the service fails with `status=237` (that is `cpupower` with "No such device", not a keyring problem of systemd), then Cool'n'Quiet in the BIOS is off (section 3). For the micro benchmarks I turn off boost and SMT during a run, that makes the times much more stable. The scripts do this as `bench` with the script from section 9 before the measurement and undo it after:

```bash
sudo bench-cpu quiet
sudo bench-cpu normal
```

With 16 GB I build with `-j5`, a heavy translation unit of QLever needs up to 3 GB with GCC and `-O3`. Sparqloscope on `dblp-medium` needs about 8 GB and fits, `dblp-large` does not.

## 11. Home Assistant

- Settings, Devices and services, add the integration "Wake on LAN" with the MAC of the PC. It creates a button entity, for example `button.wake_on_lan_aa_bb_cc_dd_ee_ff`.
- Optional the integration "Ping (ICMP)" for `qlbench`, then Home Assistant shows whether the PC is on.
- In my profile under Security a "Long-Lived Access Token" for the scripts. On the Mac it goes into the keychain and not into a repository. The hidden prompt of `security ... -w` (without a value) takes at most 128 characters and cuts the rest off without a message, the token has about 180, and then Home Assistant answers with 401. So I copy the token and take it from the clipboard, the second command must show more than 128:

```bash
security add-generic-password -U -a "$USER" -s qlbench-ha-token -w "$(pbpaste)" && pbcopy < /dev/null
security find-generic-password -s qlbench-ha-token -w | tr -d '\n' | wc -c
```

## 12. Test

```bash
ssh qlbench sudo poweroff
curl -fsS -X POST -H "Authorization: Bearer $(security find-generic-password -s qlbench-ha-token -w)" -H "Content-Type: application/json" -d '{"entity_id": "button.buro_wake_on_lan_00_d8_61_2e_e1_d2"}' http://192.168.86.198/api/services/button/press
ssh qlbench uptime
```

The address of Home Assistant in the tailnet is the MagicDNS name of the Tailscale add-on, or the Tailscale IP of the Pi with port 8123. The PC needs some time to boot, the last command only works after that.

## 13. Calibration

Once at the start I let the machine find its own limits, instead of guessing them. The script `ci-local/remote/calibrate` (next to `gccbench`) does a cold GCC build of `qlever-server` without ccache (the benchmarks of my PRs are not on master yet, the server exists in every revision) with `-j` 5, 6, 8, 10 and 12, measures time and peak memory per run and stops at the first one that runs out of memory. With `--dblp-large` it also runs one round of Sparqloscope on `dblp-large`, to see whether index build and server fit into 16 GB. On the Mac this only worked with a VM of 14 GB, natively and with the swap file the chances are better.

```bash
rsync -a ~/dev-builds/qlever/ci-local qlbench:            # from the Mac
ssh qlbench
git clone https://github.com/ad-freiburg/qlever.git ~/qlever
tmux new -s calibrate
~/ci-local/remote/calibrate --qlever ~/qlever
```

The report is in `~/calibration-<date>/calibration.md`, with one row per `-j`. All builds together take a few hours. For `dblp-large` the data must be on the machine first (`pip install qlever`, then `qlever setup-config dblp` and `qlever get-data` as in `sparqloscope/GUIDE_sparqloscope.md`), and `sparqloscope_ab.py` still reads the machine info with macOS commands (`sysctl`, `pmset`), which I have to change for Linux before that step works.

## What the scripts need from this

- the entity of the button and the address of Home Assistant in the tailnet,
- the host name `qlbench`, the scripts log in as `bench` through the entry in `~/.ssh/config`,
- `sudo bench-cpu quiet|normal|drop-caches` and `sudo poweroff` as the only root commands,
- CPU and memory of the PC (`lscpu`, `free -h`), for `-j` and for Sparqloscope, which needs about 8 GB with dblp-medium.

The automated runs (queue, Home Assistant form, reports) are described in `scripts/qlbench/README.md`, the steps to set them up in `scripts/qlbench/SETUP.md`.
