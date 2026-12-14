# GCC 13 on x86_64 like the qlbench PC (Ubuntu 24.04), only for `g++ -S`.
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      g++ libboost-dev libicu-dev libjemalloc-dev \
      libzstd-dev zlib1g-dev libbz2-dev libssl-dev \
    && rm -rf /var/lib/apt/lists/*
CMD ["/bin/bash"]
