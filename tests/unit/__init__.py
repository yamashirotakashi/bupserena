"""ユニットテスト

個別モジュール・クラス・関数の単体テスト
モックを使用した外部依存関係の分離

テスト対象:
- データモデルのバリデーション
- 設定管理ロジック
- ログ処理ロジック  
- ユーティリティ関数

実行方法:
```bash
pytest tests/unit/ -v
```

Python 3.8+ 対応
- pytest
- unittest.mock
"""

__all__ = [
    # ユニットテスト用ヘルパー（実装予定）
    # "MockMCPServer",
    # "create_test_location",  
    # "assert_valid_config",
]