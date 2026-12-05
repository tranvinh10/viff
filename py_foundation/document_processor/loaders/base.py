# Định nghĩa interface chung cho các loader

from abc import ABC, abstractmethod
from pathlib import Path

class BaseLoader(ABC):
    """Interface chung cho mọi loader đọc nội dung document."""

    @abstractmethod
    def load(self, filepath: Path) -> str:
        """Đọc file và trả về nội dung dạng text."""
        ...