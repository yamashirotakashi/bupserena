"""BupSerena 設定管理モジュール

MCPサーバー接続、災害対策ポリシー、バックアップスケジュール等の
設定管理を行うモジュール

機能:
- MCP接続設定
- バックアップポリシー設定
- ログレベル・出力先設定
- 災害対応閾値設定

Python 3.8+ 対応
- 環境変数読み込み
- YAML/JSON設定ファイル対応
- 型安全な設定管理
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    # Phase 0では未実装、将来のインポート予約
    pass

__all__: list[str] = [
    # Phase 0: 設定管理（実装予定）
    # "MCPConfig",
    # "BackupConfig",
    # "LogConfig",
    # "load_config",
]
