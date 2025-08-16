"""統合テスト

複数モジュール間の連携、外部システム（MCP）との統合テスト
実際のMCPサーバーとの通信を含むエンドツーエンドテスト

テスト対象:  
- MCP memory-bank連携
- MCP filesystem連携
- MCP knowledge-graph連携
- 災害対応ワークフロー統合

実行方法:
```bash  
pytest tests/integration/ -v --mcp-servers
```

Python 3.8+ 対応
- pytest
- pytest-asyncio
- 実MCPサーバー接続テスト
"""

__all__ = [
    # 統合テスト用ヘルパー（実装予定）
    # "setup_mcp_test_environment",
    # "test_mcp_connectivity",
    # "cleanup_mcp_test_data", 
]