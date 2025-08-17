# BupSerena 推奨コマンド

## 基本開発サイクル
```bash
# 開発環境セットアップ
make dev-setup

# 依存関係インストール
make install

# 快速テスト（開発中）
make dev-test

# 快速リント修正
make dev-lint

# コードフォーマット
make dev-format
```

## テスト実行
```bash
# 全テスト
make test

# Phase 0テスト
make test-phase-0

# ユニットテストのみ
make test-unit

# 統合テストのみ
make test-integration

# MCPテスト（MCPサーバー必要）
make test-mcp
```

## 品質チェック
```bash
# リント
make lint

# リント修正
make lint-fix

# 型チェック
make type-check

# カバレッジ
make coverage

# 全品質チェック
make check-all
```

## Phase管理
```bash
# Phase状況確認
make phase-status

# Phase進行
make phase-advance

# 緊急ロールバック
make emergency-rollback

# ヘルスチェック
make health-check
```

## 品質ゲート
```bash
# Phase 0品質ゲート
make quality-gate-phase-0

# Phase 1品質ゲート  
make quality-gate-phase-1
```