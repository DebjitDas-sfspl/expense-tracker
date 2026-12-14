import redis

from app.application.ports.cache_repository import CacheRepository


class RedisCacheRepository(CacheRepository):

    def __init__(self, redis_client: redis.Redis):
        self.redis_client = redis_client

    def get(self, key: str) -> str | None:
        value = self.redis_client.get(key)

        if value is None:
            return None

        return value

    def set(
        self,
        key: str,
        value: str,
        ttl_seconds: int
    ) -> None:
        self.redis_client.set(
            name=key,
            value=value,
            ex=ttl_seconds
        )

    def delete_pattern(self, pattern: str) -> None:
        for key in self.redis_client.scan_iter(match=pattern):
            self.redis_client.delete(key)