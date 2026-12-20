# Lidarr metadata server

Build with `podman build -t lidarr-metadata .`. This distribution extends the
[hearring-aid](https://github.com/blampe/hearring-aid) Lidarr.Metadata runtime
(70a9707), pins its digest, configures separate cache and mirror credentials,
and removes the startup configuration dump. The upstream Python 3.9 runtime
is old. Keep this service internal to Lidarr.

Serve HTTP on 5001 at the root path. Provide REDIS_HOST, CACHE_HOST,
CACHE_USER, CACHE_PASSWORD, CACHE_DATABASE, MB_HOST, MB_USER, MB_PASSWORD
and SOLR_URL (including /solr). MB_PORT defaults to 5432 and MB_DATABASE to
musicbrainz_db. Use an initialized MusicBrainz mirror and indexed Solr as
described in the [mirror guide](https://github.com/blampe/hearring-aid/blob/main/docs/self-hosted-mirror-setup.md).
Give the application a writable empty cache database and a read-only mirror
login. Inject keys for optional enrichment providers as secrets. Check the
root endpoint for the mirror data vintage and test a known artist.
