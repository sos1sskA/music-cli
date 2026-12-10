"""Music-cli — пакет для обработки музыкальных треков."""

__version__ = "1.0.0"

from .analyzers import Playlist
from .pipeline import MusicPipeline

__all__ = ["Playlist", "MusicPipeline", "__version__"]
