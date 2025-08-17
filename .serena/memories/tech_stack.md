# BupSerena 技術スタック

## 言語・フレームワーク
- **Python 3.9+**: メイン開発言語
- **Pydantic**: データバリデーションとシリアライゼーション
- **AsyncIO**: 非同期処理
- **Typing Extensions**: 型ヒント拡張

## 開発ツール
- **Pytest**: テストフレームワーク
- **MyPy**: 静的型チェッカー（strict mode）
- **Ruff**: リンター・フォーマッター
- **Pre-commit**: Git hook管理
- **Coverage**: テストカバレッジ測定

## MCP統合
- **MCP Client**: Model Context Protocol
- **Memory Integration**: メモリ統合システム
- **Knowledge Graph**: 知識グラフシステム

## アーキテクチャ
- **データクラス中心設計**: Pydantic BaseModel使用
- **モジュラー構成**: src/bupserena パッケージ構造
- **段階的実装**: Phase-based development