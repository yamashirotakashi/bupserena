# BupSerena Handover System 仕様書

**バージョン**: v1.0.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15

## 概要

Handover Systemは、BupSerenaプロジェクト開発における**セッション間の完全な状態引き継ぎ**を保証するシステムです。開発の中断・再開時に情報の喪失や作業の重複を防ぎ、**厳格な品質制約**下での継続的開発を支援します。

## 設計原理

### 1. **完全性の原則**
すべての実装状態、発見した課題、テスト結果、技術的決定を**100%記録**し、次セッションで完全に復元可能にする。

### 2. **実装記憶の原則**  
実装途中のコード片、設計決定の根拠、試行錯誤の履歴を**具体的に記録**し、次セッションでの無駄な再実装を防ぐ。

### 3. **品質保証の原則**
QualityGate監査結果、テスト実行状況、品質メトリクスを**厳格に記録**し、品質劣化の防止と継続的改善を保証する。

## システム構成

### 1. Handover.md（中核ファイル）
```markdown
# BupSerena Handover記録
# このファイルは全セッション開始時に自動読み込みされる

## セッション情報
## 現在のフェーズ  
## 完了した実装
## 実装途中の作業
## 発見した技術的課題
## テスト実行結果
## QualityGate監査結果  
## 次セッションでの実装計画
## メモ・学習事項
```

### 2. 自動管理システム
```python
# scripts/handover_system.py
class HandoverSystem:
    """Handover記録自動管理システム"""
    
    def __init__(self):
        self.handover_file = Path("Handover.md")
        self.template_manager = HandoverTemplateManager()
        self.state_detector = ImplementationStateDetector()
        self.quality_collector = QualityMetricsCollector()
        self.mcp_integrator = MCPIntegrator()
    
    async def session_start_check(self):
        """セッション開始時チェック"""
        
        if not self.handover_file.exists():
            # 初回セッション：テンプレート作成
            await self.create_initial_handover()
        else:
            # 継続セッション：前回状態の読み込みと確認
            await self.load_previous_session()
            await self.verify_continuation_readiness()
    
    async def session_suspend(self, force_update=True):
        """セッション中断時記録"""
        
        # 1. 現在の実装状態収集
        implementation_state = await self.state_detector.capture_current_state()
        
        # 2. テスト実行とその結果
        test_results = await self.run_all_tests()
        
        # 3. QualityGate監査
        quality_results = await self.quality_collector.collect_metrics()
        
        # 4. Handover.md更新
        handover_data = HandoverData(
            session_id=self.generate_session_id(),
            timestamp=datetime.now(),
            phase=self.detect_current_phase(),
            implementation_state=implementation_state,
            test_results=test_results,
            quality_results=quality_results,
            next_steps=self.plan_next_session()
        )
        
        await self.update_handover_file(handover_data)
        
        # 5. MCP統合記録
        await self.mcp_integrator.save_session_context(handover_data)
```

## セッション状態記録仕様

### 実装状態記録
```python
@dataclass
class ImplementationState:
    """実装状態完全記録"""
    
    # フェーズ情報
    current_phase: str
    phase_progress: float  # 0.0-1.0
    can_advance_phase: bool
    
    # 実装情報
    current_feature: str
    implementation_step: str
    code_snippets: Dict[str, str]  # ファイルパス: コード内容
    modified_files: List[str]
    
    # 技術情報
    technical_decisions: List[TechnicalDecision]
    discovered_issues: List[TechnicalIssue]
    design_changes: List[DesignChange]
    
    # 進捗情報
    completed_tasks: List[str]
    current_task: str
    remaining_tasks: List[str]
    estimated_completion: datetime

@dataclass  
class TechnicalDecision:
    """技術的決定記録"""
    
    timestamp: datetime
    decision_type: str
    question: str
    chosen_solution: str
    alternatives_considered: List[str]
    reasoning: str
    impact_assessment: str
    
@dataclass
class TechnicalIssue:
    """技術的課題記録"""
    
    timestamp: datetime
    severity: str  # critical, high, medium, low
    category: str  # implementation, design, testing, quality
    description: str
    reproduction_steps: List[str]
    attempted_solutions: List[str]
    current_status: str  # open, investigating, resolved
    resolution_plan: str
```

### テスト結果記録
```python
@dataclass
class TestResults:
    """テスト実行結果完全記録"""
    
    execution_timestamp: datetime
    total_tests: int
    passed_tests: int
    failed_tests: int
    skipped_tests: int
    
    # カバレッジ情報
    line_coverage: float
    branch_coverage: float
    function_coverage: float
    
    # 失敗詳細
    failed_test_details: List[FailedTestDetail]
    
    # パフォーマンス情報
    execution_time: float
    slowest_tests: List[TestPerformance]
    
    # 品質メトリクス
    test_quality_score: float
    maintainability_index: float

@dataclass
class FailedTestDetail:
    """失敗テスト詳細"""
    
    test_name: str
    test_file: str
    failure_reason: str
    error_message: str
    stack_trace: str
    suggested_fix: str
```

### QualityGate監査記録
```python
@dataclass
class QualityGateResults:
    """QualityGate監査結果完全記録"""
    
    audit_timestamp: datetime
    overall_passed: bool
    quality_score: float
    
    # 品質メトリクス
    cyclomatic_complexity: float
    technical_debt_ratio: float
    code_duplication_ratio: float
    maintainability_index: float
    
    # 制約違反
    constraint_violations: List[ConstraintViolation]
    
    # 改善推奨事項
    improvement_recommendations: List[ImprovementRecommendation]
    
    # 次セッションでの必須対応事項
    mandatory_fixes: List[MandatoryFix]

@dataclass
class ConstraintViolation:
    """制約違反記録"""
    
    constraint_type: str
    severity: str
    file_path: str
    line_number: int
    description: str
    current_value: float
    threshold_value: float
    suggested_solution: str
```

## Handover.mdテンプレート仕様

### 標準テンプレート
```markdown
# BupSerena Handover記録

## 📋 セッション情報
- **開始時刻**: {start_time}
- **終了時刻**: {end_time}  
- **セッションID**: {session_id}
- **継続セッション**: {is_continuation}

## 🎯 現在のフェーズ
- **フェーズ**: Phase {current_phase}
- **フェーズ進捗**: {phase_progress}%
- **次フェーズ移行可否**: {can_advance_phase}
- **フェーズゲート状況**: {phase_gate_status}

## ✅ 完了した実装
### Phase {phase} 実装済み機能
{completed_features_list}

### 実装完了ファイル
{completed_files_list}

## 🚧 実装途中の作業
### 現在の実装対象
- **機能**: {current_feature}
- **実装ステップ**: {implementation_step}
- **進捗**: {implementation_progress}%

### 実装中のコード片
```python
# {current_file_path}
{current_code_snippet}
```

### 実装継続に必要な情報
{continuation_requirements}

## 🔧 発見した技術的課題
### Critical Issues
{critical_issues}

### 技術的決定
{technical_decisions}

### 設計変更
{design_changes}

## 🧪 テスト実行結果
- **実行日時**: {test_execution_time}
- **全テスト数**: {total_tests}
- **成功**: {passed_tests} ✅
- **失敗**: {failed_tests} ❌  
- **カバレッジ**: {coverage}%

### 失敗テスト詳細
{failed_test_details}

### テスト品質
{test_quality_metrics}

## 🛡️ QualityGate監査結果
- **監査日時**: {audit_timestamp}
- **総合判定**: {overall_quality_passed}
- **品質スコア**: {quality_score}/100

### 制約違反
{constraint_violations}

### 必須修正事項
{mandatory_fixes}

## 📋 次セッションでの実装計画
### 即座に実行すべきタスク（優先度順）
{immediate_tasks}

### 実装継続手順
{continuation_steps}  

### 予想される課題と対策
{anticipated_challenges}

## 💡 メモ・学習事項
### 技術的発見
{technical_discoveries}

### 実装上の注意点
{implementation_notes}

### パフォーマンス考慮事項
{performance_considerations}

---
**記録システム**: BupSerena Handover System v1.0.0  
**次回読み込み**: セッション開始時に自動読み込み
```

## 自動読み込み機能

### CLAUDE.md統合
```markdown
# CLAUDE.mdでの自動読み込み設定
## 📋 セッション開始時自動確認
1. **Handover.md自動読み込み**: セッション開始時に必ず確認
2. **継続性確認**: 前セッションからの作業継続確認
3. **品質状況確認**: テスト・QualityGate状況確認
4. **フェーズゲート確認**: 現在のフェーズ移行可否確認

## 🎯 特殊プロンプト
[bupserena]         # プロジェクト切り替え + Handover.md自動読み込み
[bupserena:start]   # セッション開始（Handover完全確認）
[bupserena:handover] # Handover.md強制更新
```

### セッション開始フロー
```python
class SessionStartFlow:
    """セッション開始フロー自動化"""
    
    async def execute_start_sequence(self):
        """セッション開始シーケンス"""
        
        print("🚀 BupSerena セッション開始")
        
        # 1. Handover.md読み込み
        handover_data = await self.load_handover()
        if handover_data:
            print(f"📋 Handover読み込み完了: Session {handover_data.session_id}")
            await self.display_handover_summary(handover_data)
        else:
            print("📋 初回セッション: 新規Handover作成")
            await self.create_initial_handover()
        
        # 2. 継続作業確認
        if handover_data and handover_data.has_incomplete_work():
            print("🚧 実装途中の作業を検出")
            await self.confirm_continuation(handover_data)
        
        # 3. テスト状況確認
        test_status = await self.check_test_status()
        print(f"🧪 テスト状況: {test_status.summary}")
        
        if not test_status.all_passed:
            print("❌ 失敗テストを検出 - 新規実装は制限されます")
            await self.display_failed_tests(test_status)
        
        # 4. QualityGate確認
        qg_status = await self.check_quality_gate()
        print(f"🛡️ 品質状況: {qg_status.summary}")
        
        # 5. フェーズ状況確認
        phase_status = await self.check_phase_status()
        print(f"🎯 現在フェーズ: {phase_status.current_phase}")
        print(f"📊 進捗: {phase_status.progress}%")
        
        # 6. 次のアクション提案
        next_actions = await self.suggest_next_actions(
            handover_data, test_status, qg_status, phase_status
        )
        
        print("📋 推奨アクション:")
        for action in next_actions:
            print(f"  - {action}")
        
        return SessionStartResult(
            handover_loaded=bool(handover_data),
            tests_passing=test_status.all_passed,
            quality_gate_passed=qg_status.passed,
            can_proceed=self.can_proceed_with_implementation(),
            next_actions=next_actions
        )
```

## MCP統合機能

### Memory Integration連携
```python
class HandoverMCPIntegration:
    """Handover情報のMCP統合"""
    
    def __init__(self):
        self.memory_integration = MemoryIntegrationMCP()
        self.knowledge_graph = KnowledgeGraphMCP()
    
    async def save_session_context(self, handover_data: HandoverData):
        """セッションコンテキストのMCP保存"""
        
        # 1. Memory Integration保存
        context = {
            'project': 'bupserena',
            'session_id': handover_data.session_id,
            'phase': handover_data.phase,
            'implementation_state': handover_data.implementation_state,
            'quality_status': handover_data.quality_results,
            'next_steps': handover_data.next_steps
        }
        
        await self.memory_integration.store_context(
            f"bupserena_session_{handover_data.session_id}",
            context
        )
        
        # 2. Knowledge Graph更新
        entities = self._create_entities_from_handover(handover_data)
        relations = self._create_relations_from_handover(handover_data)
        
        await self.knowledge_graph.create_entities(entities)
        await self.knowledge_graph.create_relations(relations)
    
    async def load_session_context(self, session_id: str) -> Optional[HandoverData]:
        """セッションコンテキストのMCP読み込み"""
        
        try:
            context = await self.memory_integration.load_context(
                f"bupserena_session_{session_id}"
            )
            
            if context:
                return self._context_to_handover_data(context)
            
        except Exception as e:
            logger.warning(f"MCP context load failed: {e}")
        
        return None
```

## 品質保証統合

### Handover品質チェック
```python
class HandoverQualityChecker:
    """Handover記録品質チェック"""
    
    def validate_handover_completeness(self, handover_data: HandoverData) -> ValidationResult:
        """Handover記録完全性検証"""
        
        required_fields = [
            'session_id', 'current_phase', 'implementation_state',
            'test_results', 'quality_results', 'next_steps'
        ]
        
        missing_fields = []
        for field in required_fields:
            if not getattr(handover_data, field, None):
                missing_fields.append(field)
        
        # 実装状態の具体性チェック
        if handover_data.implementation_state:
            if not handover_data.implementation_state.code_snippets:
                missing_fields.append('code_snippets')
            
            if not handover_data.implementation_state.current_task:
                missing_fields.append('current_task')
        
        return ValidationResult(
            is_valid=len(missing_fields) == 0,
            missing_fields=missing_fields,
            completeness_score=1.0 - (len(missing_fields) / len(required_fields))
        )
    
    def validate_continuation_readiness(self, handover_data: HandoverData) -> ContinuationReadiness:
        """継続準備状況確認"""
        
        issues = []
        
        # テスト状況確認
        if handover_data.test_results.failed_tests > 0:
            issues.append("Failed tests must be fixed before continuation")
        
        # 品質状況確認  
        if not handover_data.quality_results.overall_passed:
            issues.append("Quality gate violations must be resolved")
        
        # 実装状態確認
        if not handover_data.implementation_state.next_steps:
            issues.append("Next implementation steps must be defined")
        
        return ContinuationReadiness(
            can_continue=len(issues) == 0,
            blocking_issues=issues,
            readiness_score=1.0 - (len(issues) / 10.0)  # 最大10個のチェック項目想定
        )
```

## 🔄 [bupserena]特殊プロンプト統合

### プロジェクト切り替えトリガー
**重要**: [PJINIT]の代わりに**[bupserena]**がHandover.md自動読み込みのトリガーになります。

### 使用方法

### セッション開始時
```bash
# プロジェクト切り替えと同時にHandover自動読み込み（推奨）
[bupserena]
# → 自動的にプロジェクトディレクトリに移動
# → 本ファイル（HANDOVER_SYSTEM.md）を自動読み込み
# → 前回のセッション状態を表示
# → Serena専用モードで開発継続準備完了

# または短縮形
[bup]

# または明示的なセッション開始
[bupserena:start]
```

### セッション中断時
```bash  
# セッション中断（Handover完全記録）
[bupserena:suspend]

# または手動Handover更新
[bupserena:handover]
```

### セッション継続時
```bash
# 継続セッション開始
[bupserena:continue]
```

## トラブルシューティング

### Handover.md破損時
```python
class HandoverRecovery:
    """Handover復旧システム"""
    
    async def recover_from_corruption(self):
        """Handover.md破損からの復旧"""
        
        # 1. MCP記録からの復旧試行
        latest_context = await self.memory_integration.get_latest_context('bupserena')
        
        if latest_context:
            restored_handover = self._context_to_handover_data(latest_context)
            await self.create_handover_from_data(restored_handover)
            return True
        
        # 2. Git履歴からの復旧試行
        git_version = await self.recover_from_git_history()
        if git_version:
            return True
        
        # 3. 新規作成（最終手段）
        await self.create_minimal_handover()
        return False
```

---

**最終更新**: 2025-01-15  
**システム**: BupSerena Handover System v1.0.0  
**ステータス**: 仕様確定・実装準備完了