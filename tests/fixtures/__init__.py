"""テストフィクスチャ

テストで使用するダミーデータ、モックオブジェクト、
テスト用設定ファイル等のフィクスチャ定義

フィクスチャ種類:
- テスト用Location データ
- モックMCP レスポンス
- テスト用設定ファイル
- ダミー災害シナリオデータ

使用方法:
```python
from tests.fixtures import sample_location, mock_mcp_response

def test_something(sample_location):
    assert sample_location.name == "TestLocation"
```

Python 3.8+ 対応
- pytest fixtures
- ファクトリーパターン
"""

__all__ = [
    # テストフィクスチャ（実装予定）
    # "sample_location",
    # "mock_mcp_response", 
    # "test_config_data",
    # "disaster_scenario_data",
]