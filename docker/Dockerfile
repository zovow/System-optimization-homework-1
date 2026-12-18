FROM ubuntu:24.04@sha256:fe81560990fae86dc4743202b2cb4d3df98d0bcf949173cecef15ce1127ef852
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libc6-dev binutils python3 ca-certificates \
    && rm -rf /var/lib/apt/lists/*
LABEL org.opencontainers.image.title="LLVM BOLT cold-section entry alignment experiment" \
      org.opencontainers.image.revision="4a3723bda1a66665b8a6a2a9e3d2af3abddee256"
COPY payload/baseline /opt/bolt-baseline
COPY payload/patched /opt/bolt
WORKDIR /project
COPY scripts/*.py scripts/
COPY workloads workloads/
COPY patch patch/
COPY upstream.lock.json .
RUN python3 scripts/unpack_sources.py /project/workloads/sources
CMD ["python3","scripts/experiment.py","--bolt","/opt/bolt/bin/llvm-bolt","--baseline","/opt/bolt-baseline/bin/llvm-bolt","--merge-fdata","/opt/bolt/bin/merge-fdata","--apps","/project/workloads/prebuilt","--sources","/project/workloads/sources","--out","/results","--prepare-only"]
