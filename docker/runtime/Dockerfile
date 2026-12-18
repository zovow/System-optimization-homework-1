FROM bolt-cold-align:20261130-build AS full
COPY stage-runtime.sh /stage-runtime.sh
RUN /bin/sh /stage-runtime.sh

FROM scratch
COPY --from=full /runtime/ /
ENV PATH=/usr/bin:/usr/sbin
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /project
LABEL org.opencontainers.image.title="LLVM BOLT cold-section entry alignment experiment"
LABEL org.opencontainers.image.revision="4a3723bda1a66665b8a6a2a9e3d2af3abddee256"
CMD ["/usr/bin/python3","scripts/experiment.py","--bolt","/opt/bolt/bin/llvm-bolt","--baseline","/opt/bolt-baseline/bin/llvm-bolt","--merge-fdata","/opt/bolt/bin/merge-fdata","--apps","/project/workloads/prebuilt","--sources","/project/workloads/sources","--out","/results","--prepare-only"]
