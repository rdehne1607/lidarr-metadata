"""Configure the pinned hearring-aid server before its import-time providers load."""
from pathlib import Path

path = Path("lidarrmetadata/config.py")
source = path.read_text()
start = source.index("        # TODO Replace with logging", source.index("def get_config():"))
end = source.index("    return __config", start)
# Replace upstream's full environment/config dump. Never log API keys or passwords.
source = source[:start] + '''
        env = os.environ
        cfg = __config
        cfg.ROOT_PATH = ""
        cfg.HTTP_PORT = 5001
        cfg.REDIS_HOST = cfg.EXTERNAL_LIMIT_REDIS_HOST = env["REDIS_HOST"]
        cfg.CACHE_CONFIG["default"]["endpoint"] = cfg.REDIS_HOST
        for cache in cfg.CACHE_CONFIG.values():
            if cache["cache"].endswith(".PostgresCache"):
                cache.update(endpoint=env["CACHE_HOST"], user=env["CACHE_USER"],
                             password=env["CACHE_PASSWORD"], db_name=env["CACHE_DATABASE"])
        cfg.PROVIDERS["MUSICBRAINZDBPROVIDER"][1].update(
            DB_HOST=env["MB_HOST"], DB_PORT=int(env.get("MB_PORT", "5432")),
            DB_USER=env["MB_USER"], DB_PASSWORD=env["MB_PASSWORD"],
            DB_NAME=env.get("MB_DATABASE", "musicbrainz_db"))
        cfg.PROVIDERS["SOLRSEARCHPROVIDER"][1]["SEARCH_SERVER"] = env["SOLR_URL"].rstrip("/")
''' + source[end:]
path.write_text(source)
