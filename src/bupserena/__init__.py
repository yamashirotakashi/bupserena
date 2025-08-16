"""BupSerena MCP統合システム

統一された災害対策と知識管理のためのMCPサーバー統合システム
Python 3.8+ 対応
"""

__version__ = "0.1.0"
__author__ = "BupSerena Project"
__description__ = "MCP統合による統一災害対策・知識管理システム"

# Phase 0: 基盤コンポーネント
from . import config, logging, models

__all__ = [
    "models",
    "config",
    "logging",
    "__version__",
    "__author__",
    "__description__",
]
