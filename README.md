# BupSerena - Backup Serena System

**バージョン**: v2.0.0  
**プロジェクト**: NEXTMCPサブプロジェクト  
**作成日**: 2025-01-15  
**制約統合**: 2025-01-28 - 厳格実装制約適用

## 概要

BupSerena（Backup Serena）は、Serena MCPサーバー不調時の代替システムとして設計された、MCP協調型コード解析・支援システムです。Serenaの機能を包括的にカバーしつつ、Claude Code環境での統合対話モードを提供します。

## ⚠️ 厳格実装制約 - 絶対遵守事項

**制約違反 = プロジェクト失敗**として扱われる絶対条件：

### 🧪 TDD厳守制約
- **テストファースト絶対**: 実装前に必ずテストを作成
- **形式的実装禁止**: テストが通るだけの最小実装のみ許可
- **フェーズゲート制御**: 100%テスト成功なしには次フェーズに進行不可
- **品質基準**: カバレッジ90%以上、複雑度5以下、技術的負債ゼロ

### 📋 セッション管理制約
- **Handover.md必須**: 全実装状態を完全記録
- **セッション中断対応**: いつでも中断・再開可能な状態維持
- **QGate監査統合**: フェーズ移行時の品質監査必須
- **自動読み込み**: CLAUDE.md経由でHandover.md自動参照

### 🛠️ 使用ツール制約
- **Serena MCP subagent専用**: コード操作はSerenaのみ使用
- **禁止ツール**: Read, Write, Edit, MultiEdit, Bash（直接使用禁止）
- **MCP統合**: Memory Integration, Knowledge Graph, Sequential Thinking必須活用
- **品質保証**: 全操作でQualityGate監査実行

**これらの制約に違反した場合、直ちにプロジェクト停止となります。**

## 主要機能

### 🔍 コード解析エンジン
- **セマンティック解析**: AST解析による構造理解
- **依存関係分析**: モジュール・クラス・関数レベルの関連性マッピング
- **品質メトリクス**: 複雑度、保守性、テスト網羅率の評価
- **リスク検出**: 潜在的バグ、パフォーマンス問題、セキュリティリスクの特定

### 🤖 MCP協調システム
- **Memory Integration**: プロジェクトコンテキストの永続化
- **Knowledge Graph**: シンボル関係のグラフ化
- **Sequential Thinking**: 段階的推論による解析深化
- **Zen Consensus**: 多モデル合議による品質判定

### 🛠️ Claude Code統合
- **対話モード**: 自然言語による解析指示
- **リアルタイム分析**: コード変更の即座反映
- **段階実装**: 非破壊的なリファクタリング支援
- **状況適応**: プロジェクト状況に応じた解析戦略切り替え

## システム要件

### 前提条件
- Python 3.9+
- Claude Code CLI環境
- 必須MCPサーバー: memory-integration, knowledge-graph, sequential-thinking, zen
- 推奨メモリ: 4GB以上

### 依存関係
```
ast-tools>=1.5.0
networkx>=2.8
pandas>=1.5.0
numpy>=1.23.0
pydantic>=1.10.0
asyncio>=3.9.0
pathlib>=1.0.0
```

## クイックスタート

### 1. インストール
```bash
cd /mnt/c/Users/tky99/DEV/nextmcp/bupserena
pip install -r requirements.txt
python scripts/setup.py install
```

### 2. 基本使用
```bash
# 単体起動
python -m bupserena.main --analyze ./src

# Claude Code統合モード
python -m bupserena.claude_integration --interactive
```

### 3. 対話モード
```python
# Claude Code内での使用例
[bupserena] analyze current_project --deep
[bupserena] refactor recommendations --safe-only
[bupserena] dependency map --visual
```

## 設計思想

### 段階的アプローチ
1. **Phase 0**: 基本解析機能（AST、依存関係）
2. **Phase 1**: MCP統合とメモリ機能
3. **Phase 2**: Claude Code対話モード
4. **Phase 3**: 高度解析と自動化機能

### 制約事項遵守
- **非破壊原則**: 既存コードへの変更は最小限
- **段階実装**: 機能追加は段階的に検証
- **品質優先**: パフォーマンスより正確性を重視
- **保守性重視**: 可読性と保守性を最優先
- **TDD絶対遵守**: テストファースト開発の完全適用
- **Serena専用開発**: コード操作は必ずSerena MCP経由

## プロジェクト構成

```
bupserena/
├── README.md              # 本ファイル
├── ARCHITECTURE.md        # システム設計書
├── IMPLEMENTATION_PLAN.md # 実装計画書
├── CLAUDE_CODE_INTEGRATION.md # Claude Code統合仕様
├── PHASE_DESIGN.md        # 段階設計書
├── docs/                  # 詳細ドキュメント
├── src/                   # ソースコード
│   ├── core/             # 核心機能
│   ├── analyzers/        # 解析エンジン
│   ├── mcp_adapters/     # MCP連携
│   └── claude_integration/ # Claude Code統合
├── config/               # 設定ファイル
├── tests/               # テストスイート
└── scripts/             # ユーティリティスクリプト
```

## 開発状況

- [x] **Phase 0**: プロジェクト初期化
- [ ] **Phase 1**: 基本解析エンジン実装
- [ ] **Phase 2**: MCP統合層開発
- [ ] **Phase 3**: Claude Code統合

## コントリビューション

### 開発ガイドライン
1. **TDD厳守**: テスト作成→失敗確認→実装→成功確認のサイクル必須
2. **Serena専用**: 全コード操作はSerena MCP subagentのみ使用
3. **フェーズ管理**: 段階実装計画に準拠、QGate監査必須
4. **セッション継続**: Handover.mdによる完全状態記録
5. **品質保証**: 全変更にテストと文書化を必須
6. **制約尊重**: 既存システムへの影響最小化
7. **文書更新**: 変更時は関連ドキュメント更新

### 🚫 使用禁止ツール
- **Read**: ファイル読み取りはSerena経由
- **Write**: ファイル作成はSerena経由
- **Edit**: ファイル編集はSerena経由
- **MultiEdit**: 複数ファイル編集はSerena経由
- **Bash**: コマンド実行は制限的に使用

### 課題追跡
- GitHub Issues: 機能要求、バグ報告
- Memory Integration MCP: 開発進捗記録
- Knowledge Graph MCP: 技術決定履歴

## ライセンス

MIT License - 詳細は LICENSE ファイルを参照

## 関連プロジェクト

- **NEXTMCP**: 親プロジェクト
- **Serena**: 代替対象システム
- **QualityGate**: 品質保証システム
- **Claude Code**: 統合対象環境

## サポート

- **ドキュメント**: `/docs` ディレクトリ
- **実装例**: `/scripts/examples` ディレクトリ
- **テスト**: `python -m pytest tests/`
- **デバッグ**: `python -m bupserena.debug --verbose`

---

**最終更新**: 2025-01-28 - 厳格実装制約統合完了  
**メンテナー**: NEXTMCP開発チーム  
**ステータス**: TDD制約適用済み開発フェーズ（v2.0.0）  
**品質状態**: 絶対遵守制約下での着実な実装体制確立