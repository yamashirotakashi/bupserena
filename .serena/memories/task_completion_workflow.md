# BupSerena タスク完了ワークフロー

## TDD実装サイクル（必須）
1. **Red**: テスト作成→テスト実行（失敗確認）
2. **Green**: 最小実装→テスト実行（成功確認）
3. **Refactor**: リファクタリング→テスト実行（成功維持）

## 品質チェック（実装後必須）
```bash
# 1. コードフォーマット
make dev-format

# 2. リント修正
make dev-lint

# 3. 型チェック
make type-check

# 4. テスト実行
make test-phase-0  # Phase 0の場合

# 5. カバレッジ確認
make coverage
```

## 品質ゲート通過（Phase完了時）
```bash
make quality-gate-phase-0  # Phase 0の場合
```

## コミット前チェック
```bash
# Pre-commitフック実行
make pre-commit

# 全品質チェック
make check-all
```

## Phase進行時
```bash
# Phase状況確認
make phase-status

# Phase進行（品質ゲート通過後）
make phase-advance
```

## トラブル時
```bash
# ヘルスチェック
make health-check

# 緊急ロールバック
make emergency-rollback
```