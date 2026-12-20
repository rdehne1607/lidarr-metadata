FROM docker.io/blampe/lidarr.metadata@sha256:c53696b13a53105f4e616c6a75f4b0678d52cb1cf5e359bc4e641570b298d4e2
USER root
WORKDIR /metadata
COPY configure.py /tmp/configure.py
RUN python /tmp/configure.py && python -m compileall -q lidarrmetadata
LABEL org.opencontainers.image.source="https://github.com/rdehne1607/lidarr-metadata"
ENV ROOT_PATH="" DEBUG=false PRODUCTION=false USE_CACHE=true ENABLE_STATS=false PYTHONDONTWRITEBYTECODE=1
EXPOSE 5001
USER 1000:1000
ENTRYPOINT ["lidarr-metadata-server"]
