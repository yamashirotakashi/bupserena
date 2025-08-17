# BupSerena コードベース構造

## ディレクトリ構成
```
bupserena/
├── src/bupserena/           # メインパッケージ
│   ├── __init__.py          # パッケージ初期化
│   ├── models/              # データモデル
│   │   ├── __init__.py
│   │   └── core.py          # コアデータクラス
│   ├── config/              # 設定管理
│   │   └── __init__.py
│   └── logging/             # ログ管理
│       └── __init__.py
├── tests/                   # テストスイート
│   ├── __init__.py
│   ├── conftest.py         # pytest設定
│   ├── unit/               # ユニットテスト
│   ├── integration/        # 統合テスト
│   ├── phase_0/            # Phase 0特化テスト
│   ├── fixtures/           # テストフィクスチャ
│   ├── test_models.py      # モデルテスト
│   └── test_quality_constraints.py
├── config/                  # 設定ファイル
├── docs/                   # ドキュメント
├── scripts/                # ユーティリティスクリプト
├── pyproject.toml          # プロジェクト設定
├── Makefile               # 開発タスク
├── requirements.txt        # 本番依存関係
└── requirements-dev.txt    # 開発依存関係
```

## 主要ファイル
- **core.py**: データクラス定義（Location, Symbol, QualityIssue等）
- **conftest.py**: pytest共通設定
- **Makefile**: 開発ワークフロー自動化
- **pyproject.toml**: パッケージ・ツール設定