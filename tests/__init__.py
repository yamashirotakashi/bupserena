"""BupSerena テストスイート

TDD（Test-Driven Development）によるBupSerenaシステムの品質保証
各フェーズごとに構造化されたテスト実行環境

テスト構造:
- phase_0: Phase 0基盤機能テスト
- unit: ユニットテスト（個別モジュール） 
- integration: 統合テスト（MCP連携等）
- fixtures: テストデータ・フィクスチャ

Python 3.8+ 対応
- pytest
- pytest-asyncio (非同期テスト)
- pytest-mock (モック機能)
"""

__all__ = [
    # テストユーティリティ（実装予定）
    # "setup_test_environment",
    # "cleanup_test_data",
    # "mock_mcp_server",
]