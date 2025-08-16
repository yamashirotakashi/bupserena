# BupSerena プロジェクト憲章

**バージョン**: v1.0.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15

## 📋 グローバルルール継承
@/mnt/c/Users/tky99/DEV/CLAUDE.md

## 🎯 プロジェクト概要

BupSerena（Backup Serena）は、Serena MCP不調時の代替システムとして設計された、MCP協調型コード解析・支援システムです。**厳格な品質制約と段階実装原則**に基づいて開発されます。

## 🚨 絶対遵守制約（違反 = プロジェクト失敗）

### 1. **TDD厳守（テストファースト）**
```bash
# 実装前に必ずテストを作成
# ❌ 実装 → テスト（禁止）
# ✅ テスト → 実装 → リファクタリング（必須）

# 品質基準
- テストカバレッジ: Phase 0-1は90%以上、Phase 2-4は80%以上
- 形だけの実装・テストは絶対禁止
- 全テストが成功するまで次ステップ進行禁止
```

### 2. **フェーズ管理厳格化**
```python
# フェーズ移行判定
PHASE_GATE_CRITERIA = {
    "phase_0_to_1": {
        "all_tests_pass": True,
        "coverage_above_90": True,
        "no_lint_warnings": True,
        "type_check_100": True,
        "handover_updated": True
    }
}

# セッション管理
- セッション中断時: 必ず作業状態をHandover.mdに記録
- セッション切り替え時: QualityGate監査必須
- 実装途中での強制中断禁止
```

### 3. **Handover.md完全記録システム**
```markdown
# Handover.md必須記録項目
## 現在のフェーズ
## 完了した実装
## 実装途中の作業（具体的なコード片と進捗）
## 発見した技術的課題
## 次セッションでの実装計画
## テスト実行結果
## QualityGate監査結果
```

### 4. **自動読み込み強制**
```bash
# セッション開始時の必須確認
1. CLAUDE.mdの自動読み込み確認
2. Handover.mdの存在確認・自動読み込み
3. 前セッションからの継続性確認
4. フェーズゲート状況確認

# 実装途中での切り替え時
1. 現在の実装状態をHandover.mdに完全記録
2. テスト実行状態の記録
3. 次回開始時の復旧手順記載
```

### 5. **Serena限定開発（他ツール使用禁止）**
```python
# 許可されたツール（これ以外使用禁止）
ALLOWED_TOOLS = [
    "mcp__sequential-thinking__*",  # Serena MCP
    "mcp__zen__*",                  # Zen MCP（合議・検証時のみ）
    "mcp__memory-integration__*",   # メモリ統合
    "mcp__knowledge-graph__*",      # 知識グラフ
    "mcp__filesystem__*"            # ファイル操作（最小限）
]

# 禁止ツール
FORBIDDEN_TOOLS = [
    "Read", "Write", "Edit", "MultiEdit",  # 従来のClaude Code編集ツール
    "Bash",                                # 直接的なBash実行
    "WebFetch", "WebSearch",              # Web関連（緊急時以外）
    # すべての非MCP系ツール
]
```

## 📊 品質実装プロセス

### Phase 0: 基盤確立（TDD必須）
```bash
# 実装順序（絶対変更禁止）
1. テストケース設計・実装
2. テストが失敗することを確認
3. 最小限の実装でテスト通過
4. リファクタリング
5. Handover.md更新
6. QualityGate監査
7. Phase移行判定
```

### セッション管理プロセス
```python
# セッション開始時（必須実行）
def session_start():
    """セッション開始時必須処理"""
    
    # 1. Handover.md確認
    handover = load_handover_md()
    if handover.has_incomplete_work():
        display_continuation_plan()
        confirm_continuation()
    
    # 2. フェーズ状況確認
    current_phase = detect_current_phase()
    phase_status = check_phase_gate_status(current_phase)
    
    # 3. テスト実行状況確認
    test_results = run_all_tests()
    if not test_results.all_passed:
        block_new_implementation()
        require_test_fix()
    
    # 4. QualityGate状況確認
    qg_status = check_quality_gate()
    display_quality_dashboard()

# セッション中断時（必須実行）
def session_suspend():
    """セッション中断時必須処理"""
    
    # 1. 実装状態の完全記録
    implementation_state = capture_current_implementation()
    
    # 2. テスト実行とその結果記録
    test_results = run_all_tests()
    
    # 3. Handover.md完全更新
    update_handover_md({
        'phase': get_current_phase(),
        'implementation_state': implementation_state,
        'test_results': test_results,
        'next_steps': plan_next_session(),
        'technical_debt': analyze_technical_debt(),
        'quality_metrics': get_quality_metrics()
    })
    
    # 4. QualityGate記録
    log_session_to_quality_gate()
```

## 🔧 実装制約詳細

### コード品質制約
```python
# 絶対品質基準（違反でフェーズロールバック）
QUALITY_CONSTRAINTS = {
    'max_cyclomatic_complexity': 8,      # Phase 0-1は特に厳格
    'max_function_length': 40,           # 40行以内
    'max_class_length': 200,             # 200行以内
    'min_test_coverage': 0.9,            # Phase 0-1: 90%
    'max_technical_debt_ratio': 0.02,    # 2%以内
    'max_code_duplication': 0.03         # 3%以内
}

# 実装時リアルタイムチェック
class QualityEnforcer:
    """品質強制システム"""
    
    def before_implementation(self):
        """実装前チェック"""
        # テストが先に書かれているか確認
        if not self.test_exists_for_feature():
            raise TDDViolationError("テストを先に書いてください")
    
    def after_implementation(self):
        """実装後チェック"""
        # 品質制約確認
        violations = self.check_quality_constraints()
        if violations:
            raise QualityViolationError(violations)
        
        # テスト実行確認
        test_results = self.run_tests()
        if not test_results.all_passed:
            raise TestFailureError("全テストが成功するまで進行禁止")
```

### Serena専用開発フロー
```python
# Serena MCPのみを使用した開発フロー
class SerenaOnlyDevelopment:
    """Serena限定開発プロセス"""
    
    def __init__(self):
        self.serena_mcp = SequentialThinkingMCP()
        self.zen_mcp = ZenMCP()  # 合議・検証時のみ
        self.forbidden_tools = ['Read', 'Write', 'Edit', 'MultiEdit', 'Bash']
    
    async def implement_feature(self, feature_spec):
        """Serena限定実装プロセス"""
        
        # 1. Serenaによる段階的設計
        design = await self.serena_mcp.design_feature(feature_spec)
        
        # 2. TDD実装プロセス
        for step in design.implementation_steps:
            # テスト設計
            test_design = await self.serena_mcp.design_test(step)
            
            # テスト実装（Serenaガイド）
            await self.serena_mcp.implement_test(test_design)
            
            # 実装（Serenaガイド）
            await self.serena_mcp.implement_feature(step)
            
            # リファクタリング（Serenaガイド）
            await self.serena_mcp.refactor_if_needed()
        
        # 3. Zen合議による品質確認（必要に応じて）
        if self.is_critical_feature(feature_spec):
            quality_verdict = await self.zen_mcp.consensus_quality_check()
            
        return implementation_result
    
    def validate_tool_usage(self, tool_name):
        """ツール使用妥当性確認"""
        if tool_name in self.forbidden_tools:
            raise ForbiddenToolError(f"{tool_name}の使用は禁止されています")
```

## 📁 Handover記録システム

### Handover.md自動生成・更新
```python
# scripts/handover_manager.py
class HandoverManager:
    """Handover記録管理システム"""
    
    def generate_handover_template(self):
        """Handover.mdテンプレート生成"""
        return """
# BupSerena Handover記録

## セッション情報
- **開始時刻**: {start_time}
- **終了時刻**: {end_time}
- **セッションID**: {session_id}

## 現在のフェーズ
- **フェーズ**: {current_phase}
- **フェーズ進捗**: {phase_progress}%
- **次フェーズ移行可否**: {can_advance}

## 完了した実装
### Phase {phase} 実装済み機能
{completed_features}

## 実装途中の作業
### 現在の実装対象
{current_implementation}

### コード実装状況
```python
{current_code_snippet}
```

### 実装進捗
{implementation_progress}

## 発見した技術的課題
{technical_issues}

## テスト実行結果
- **全テスト数**: {total_tests}
- **成功**: {passed_tests}
- **失敗**: {failed_tests}
- **カバレッジ**: {coverage}%

## QualityGate監査結果
{quality_gate_results}

## 次セッションでの実装計画
### 即座に実行すべきタスク
{immediate_tasks}

### 実装継続手順
{continuation_steps}

## メモ・学習事項
{notes_and_learnings}
"""
    
    def update_handover(self, session_data):
        """Handover.md更新"""
        
        template = self.generate_handover_template()
        content = template.format(**session_data)
        
        # ファイル更新
        with open('Handover.md', 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Memory Integration記録
        self.save_to_memory_integration(session_data)
        
        # Knowledge Graph更新
        self.update_knowledge_graph(session_data)
```

## 🔄 QualityGate統合

### 必須監査プロセス
```python
# QualityGate統合プロセス
class QualityGateIntegration:
    """QualityGate統合システム"""
    
    def __init__(self):
        self.quality_gate = QualityGateClient()
        self.metrics_collector = MetricsCollector()
    
    async def session_quality_audit(self):
        """セッション品質監査"""
        
        # 1. コード品質メトリクス収集
        code_metrics = self.metrics_collector.collect_code_metrics()
        
        # 2. テスト品質確認
        test_metrics = self.metrics_collector.collect_test_metrics()
        
        # 3. 実装品質確認
        impl_metrics = self.metrics_collector.collect_implementation_metrics()
        
        # 4. QualityGateに送信
        audit_result = await self.quality_gate.submit_audit({
            'project': 'bupserena',
            'session_id': self.get_session_id(),
            'metrics': {
                'code': code_metrics,
                'test': test_metrics,
                'implementation': impl_metrics
            }
        })
        
        # 5. 監査結果処理
        if not audit_result.passed:
            self.handle_quality_failure(audit_result)
        
        return audit_result
    
    def handle_quality_failure(self, audit_result):
        """品質監査失敗時の処理"""
        
        # 実装進行の停止
        self.block_implementation()
        
        # 問題の詳細記録
        self.record_quality_issues(audit_result.issues)
        
        # Handover記録
        self.update_handover_with_issues(audit_result)
        
        # 修正計画の策定要求
        self.require_fix_plan()
```

## 📋 次セッション最優先タスク

**状態**: **BupSerena Phase 0 開始準備完了**

### 🔥 **Phase 0: 基盤確立実装（2025-01-15設定）**
**プロジェクト**: `/mnt/c/Users/tky99/DEV/nextmcp/bupserena`
**状況**: 制約統合完了 - Phase 0実装開始準備完了
**実装**: TDD厳守による基盤確立
**緊急度**: 🔴 **CRITICAL - 即座実装開始必須**

**実装開始コマンド**:
```bash
cd /mnt/c/Users/tky99/DEV/nextmcp/bupserena
[serena] Phase 0: TDD基盤確立開始
```

**Critical Success Factors**:
- TDD原則100%遵守（テスト→実装→リファクタリング）
- Serena-only実装（禁止ツール使用禁止）
- 完全なHandover.md記録維持
- QualityGate監査必須クリア

## 🔄 [bupserena]特殊プロンプト自動処理

### プロジェクト切り替えシステム
**[bupserena]** または **[bup]** を宣言すると、以下が自動実行されます：

1. **BupSerenaプロジェクトディレクトリへの自動移動**:
   ```bash
   cd /mnt/c/Users/tky99/DEV/nextmcp/bupserena
   ```

2. **Handover.md自動読み込み**:
   ```bash
   cat docs/HANDOVER_SYSTEM.md
   # 前回の作業状態、現在のフェーズ確認
   # 実装継続ポイントを表示
   # テスト実行結果、品質メトリクス確認
   ```

3. **現在フェーズ確認とゲート状態チェック**:
   ```bash
   # フェーズ進行状態確認
   # テストカバレッジ状態確認
   # QualityGateゲート状態確認
   ```

4. **Serena subagent専用モード起動**:
   ```bash
   # MCPシンボル解析、リファクタリング特化モード
   # TDD原則強制モード
   # システム・アーキテクチャ解析に特化
   ```

5. **実装継続の準備完了確認と次のアクション提案**

### BupSerena専用プロンプト
```bash
# プロジェクト切り替え
[bupserena]           # BupSerenaプロジェクト切り替え + Handover.md自動読み込み

# Phase管理
[bupserena:phase0]    # Phase 0実装モード
[bupserena:phase1]    # Phase 1実装モード（Phase 0完了後のみ）

# 品質管理
[bupserena:qg]        # QualityGate監査実行
[bupserena:test]      # 全テスト実行 + カバレッジ確認
[bupserena:handover]  # Handover.md強制更新

# セッション管理
[bupserena:start]     # セッション開始（Handover読み込み）
[bupserena:suspend]   # セッション中断（Handover完全記録）
[bupserena:continue]  # セッション継続（前回からの復旧）
```

## ⚠️ 警告・禁止事項

### 🚫 絶対禁止事項
1. **テスト後実装**: 実装→テストの順序は絶対禁止
2. **形だけの品質**: カバレッジを稼ぐだけの無意味なテスト禁止
3. **フェーズ飛び越し**: Phase移行判定をパスしない限り次Phase進行禁止
4. **禁止ツール使用**: Read/Write/Edit/MultiEdit/Bash使用絶対禁止
5. **Handover記録忘れ**: セッション中断・終了時のHandover.md更新忘れ禁止

### ⚡ 緊急時対応
```python
# 緊急時のみ許可される例外対応
EMERGENCY_EXCEPTIONS = {
    "system_crash": {
        "allowed_tools": ["Bash"],  # システム復旧時のみ
        "duration": "30min",
        "approval_required": True
    },
    "data_recovery": {
        "allowed_tools": ["Read", "Write"],  # データ復旧時のみ
        "duration": "15min", 
        "approval_required": True
    }
}
```

---

**最終更新**: 2025-01-15  
**制約統合**: 完了  
**次ステップ**: Phase 0 TDD基盤確立実装開始