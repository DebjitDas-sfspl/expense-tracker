
from abc import ABC, abstractmethod


class CacheRepository(ABC):

    @abstractmethod
    def get(self, key: str) -> str | None:
        pass

    @abstractmethod
    def set(
        self,
        key: str,
        value: str,
        ttl_seconds: int
    ) -> None:
        pass

    @abstractmethod
    def delete_pattern(self, pattern: str) -> None:
        pass
