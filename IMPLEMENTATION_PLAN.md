# BupSerena 実装計画書

**バージョン**: v2.0.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15

## 🚨 厳格な実装制約統合

**警告**: この実装計画は**厳格な品質制約とTDD原則**に基づいて設計されています。以下の制約違反は**プロジェクト失敗**を意味します。

### 絶対遵守制約
1. **TDD厳守**: テスト → 実装 → リファクタリング（順序厳守）
2. **フェーズ管理**: セッション中断・QG監査必須
3. **Handover記録**: 実装記憶の完全記録・次セッション引き継ぎ
4. **自動読み込み**: セッション開始時のHandover.md必須確認
5. **Serena限定**: Serena subagent/MCPのみ使用、他ツール使用禁止

## 実装戦略概要

BupSerenaの開発は、**TDD原則100%遵守**と**段階的品質保証**を基盤とした、極めて厳格なアプローチを採用します。各フェーズで**完全なテスト実装先行**と**QualityGate監査**を実施し、制約条件を厳守した実装を行います。

## 実装フェーズ設計（TDD厳守）

### Phase 0: 基盤準備 (Week 1-2) - **TDD完全実装**

#### 0.1 プロジェクト初期化（テストファースト必須）
```bash
# TDD実装順序（絶対変更禁止）
1. テスト基盤構築・テスト実装
2. テストが失敗することを確認
3. 最小限実装でテスト通過
4. リファクタリング
5. Handover.md更新
6. QualityGate監査
7. 次ステップ移行判定

# 実装タスク（TDD順序）
- pytest基盤構築とテンプレート作成
- 品質制約テスト実装（複雑度・カバレッジ等）
- プロジェクト構造テスト実装
- 基本パッケージ設定テスト実装
- CI/CD パイプラインテスト実装
- テスト失敗確認
- 最小限実装
- 全テスト通過確認
- Handover記録システム実装
```

**TDD成果物**:
- **テスト**: 包括的テストスイート（90%+ カバレッジ）
- **実装**: 完全なプロジェクト構造（テスト駆動）
- **品質**: `pyproject.toml`, `requirements.txt`（制約強化版）
- **データ**: テスト用データセット（Edge case含む）
- **自動化**: GitHub Actions設定（品質ゲート統合）
- **記録**: Handover.mdシステム（自動生成）
- **文書**: 開発者向けREADME（TDD手順含む）

**TDD検証基準（Phase移行絶対条件）**:
- [ ] **テストファースト**: 全機能がテスト先行で実装済み
- [ ] **テストカバレッジ**: 90%以上達成
- [ ] **全テスト成功**: 失敗テスト0件
- [ ] **品質制約**: 複雑度・重複度・技術的負債すべてクリア
- [ ] **型チェック**: mypy 100%パス（警告0件）
- [ ] **リンター**: ruff 警告0件
- [ ] **Handover記録**: 完全な実装記憶記録
- [ ] **QualityGate**: 監査100%パス
- [ ] **セッション管理**: 中断・再開機能テスト成功

#### 0.2 基本データモデル実装（TDD厳守）
```python
# テストファースト実装順序
# 1. tests/models/test_analysis_models.py （テスト先行実装）
class TestProjectAnalysis:
    def test_project_analysis_creation(self):
        """プロジェクト解析結果作成テスト - 実装前に作成"""
        # Edge caseも含む包括的テスト
        pass
    
    def test_project_analysis_validation(self):
        """データ妥当性検証テスト"""
        pass
    
    def test_project_analysis_serialization(self):
        """シリアライゼーションテスト"""
        pass

# 2. テスト失敗確認
# 3. src/models/analysis_models.py （最小限実装）
@dataclass
class ProjectAnalysis:
    """プロジェクト解析結果 - TDD実装"""
    project_path: Path
    total_files: int
    analysis_timestamp: datetime
    
    def __post_init__(self):
        """テスト駆動バリデーション"""
        if self.total_files < 0:
            raise ValueError("total_files must be non-negative")
        if not self.project_path.exists():
            raise ValueError(f"project_path does not exist: {self.project_path}")

# 4. リファクタリング（テスト通過維持）
# 5. 段階的フィールド追加（各追加前にテスト追加）
```

**TDD実装指針**:
- **テストファースト**: 全データモデルのテスト先行実装
- **エッジケース**: 境界値・異常系テストの完全実装
- **検証機能**: Pydanticベース検証（テスト駆動）
- **型安全性**: mypy 100%準拠（テスト検証）
- **シリアライゼーション**: JSON対応（テスト検証）
- **拡張性**: 段階的フィールド拡張（テスト先行）
- **不変性**: immutable設計（テスト検証）
- **パフォーマンス**: ベンチマークテスト実装

### Phase 1: 基本解析エンジン (Week 3-4)

#### 1.1 AST解析器実装
```python
# src/analyzers/ast_analyzer.py
class ASTAnalyzer:
    """段階的AST解析実装"""
    
    def __init__(self):
        # Phase 1: 基本機能のみ
        self.supported_languages = ['python']
        self.complexity_calculator = None  # Phase 2で実装
    
    def parse_file(self, file_path: Path) -> ast.AST:
        """基本AST解析 - Phase 1実装"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                source = f.read()
            return ast.parse(source, filename=str(file_path))
        except SyntaxError as e:
            logger.warning(f"Syntax error in {file_path}: {e}")
            return None
        except Exception as e:
            logger.error(f"Failed to parse {file_path}: {e}")
            return None
    
    def extract_basic_symbols(self, ast_node: ast.AST) -> List[Symbol]:
        """基本シンボル抽出 - Phase 1実装"""
        # 関数とクラス定義のみ
        symbols = []
        for node in ast.walk(ast_node):
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                symbol = Symbol(
                    name=node.name,
                    type=SymbolType.FUNCTION if isinstance(node, ast.FunctionDef) else SymbolType.CLASS,
                    location=Location(
                        line=node.lineno,
                        column=node.col_offset
                    )
                )
                symbols.append(symbol)
        return symbols
```

**Phase 1制約事項**:
- Python ファイルのみ対応
- 基本シンボル抽出のみ（関数、クラス）
- 複雑度計算は Phase 2 で実装
- エラーハンドリング優先

#### 1.2 ファイル解析パイプライン
```python
# src/core/file_analyzer.py
class FileAnalyzer:
    """ファイル解析コントローラー"""
    
    def __init__(self):
        self.ast_analyzer = ASTAnalyzer()
        self.supported_extensions = {'.py'}  # Phase 1
        
    async def analyze_file(self, file_path: Path) -> Optional[FileAnalysis]:
        """段階的ファイル解析実装"""
        
        # Phase 1: 基本検証のみ
        if not self._is_supported_file(file_path):
            return None
            
        if not self._is_safe_size(file_path):
            logger.warning(f"File too large, skipping: {file_path}")
            return None
        
        try:
            # Phase 1: 基本解析のみ
            ast_result = self.ast_analyzer.parse_file(file_path)
            if ast_result is None:
                return None
                
            symbols = self.ast_analyzer.extract_basic_symbols(ast_result)
            
            return FileAnalysis(
                file_path=file_path,
                language='python',
                lines_of_code=self._count_lines(file_path),
                symbols=symbols,
                analysis_timestamp=datetime.now()
                # Phase 2で追加: complexity_metrics, quality_score等
            )
            
        except Exception as e:
            logger.error(f"File analysis failed for {file_path}: {e}")
            return None
    
    def _is_supported_file(self, file_path: Path) -> bool:
        """対応ファイル判定 - Phase 1"""
        return file_path.suffix in self.supported_extensions
        
    def _is_safe_size(self, file_path: Path, max_size: int = 10*1024*1024) -> bool:
        """ファイルサイズ安全性チェック"""
        try:
            return file_path.stat().st_size <= max_size
        except:
            return False
```

### Phase 2: 品質解析機能 (Week 5-6)

#### 2.1 複雑度解析実装
```python
# src/analyzers/complexity_analyzer.py
class ComplexityAnalyzer:
    """複雑度解析器 - Phase 2実装"""
    
    def calculate_cyclomatic_complexity(self, ast_node: ast.AST) -> int:
        """循環複雑度計算"""
        complexity = 1  # 基底複雑度
        
        for node in ast.walk(ast_node):
            # 分岐点をカウント
            if isinstance(node, (ast.If, ast.While, ast.For, ast.With)):
                complexity += 1
            elif isinstance(node, ast.ExceptHandler):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
                
        return complexity
    
    def calculate_cognitive_complexity(self, ast_node: ast.AST) -> int:
        """認知複雑度計算 - 段階的実装"""
        # Phase 2: 基本実装
        # Phase 3: ネスト構造重み付け
        pass
```

#### 2.2 品質メトリクス統合
```python
# src/analyzers/quality_analyzer.py
class QualityAnalyzer:
    """品質解析器 - Phase 2拡張"""
    
    def __init__(self):
        self.complexity_analyzer = ComplexityAnalyzer()
        self.smell_detectors = {}  # Phase 3で実装
    
    def analyze_quality(self, file_analysis: FileAnalysis) -> QualityMetrics:
        """品質メトリクス解析 - Phase 2実装"""
        
        # Phase 2: 基本メトリクスのみ
        metrics = QualityMetrics(
            cyclomatic_complexity=self._calc_avg_complexity(file_analysis),
            lines_of_code=file_analysis.lines_of_code,
            function_count=self._count_functions(file_analysis),
            class_count=self._count_classes(file_analysis)
            # Phase 3で追加: code_smells, maintainability_index等
        )
        
        return metrics
```

### Phase 3: MCP統合層 (Week 7-8)

#### 3.1 Memory Integration連携
```python
# src/mcp_adapters/memory_adapter.py
class MemoryIntegrationAdapter:
    """Memory Integration MCP連携 - Phase 3実装"""
    
    def __init__(self):
        self.client = None
        self.connection_timeout = 30
        self.retry_count = 3
    
    async def connect(self) -> bool:
        """MCP接続確立 - 段階的実装"""
        try:
            # Phase 3: 基本接続のみ
            self.client = await self._create_mcp_client()
            return await self._test_connection()
        except Exception as e:
            logger.error(f"Memory Integration connection failed: {e}")
            return False
    
    async def save_analysis_context(self, analysis: ProjectAnalysis) -> bool:
        """解析コンテキスト保存"""
        if not self.client:
            return False
            
        try:
            # Phase 3: 基本保存機能
            context_data = {
                'project_path': str(analysis.project_path),
                'timestamp': analysis.analysis_timestamp.isoformat(),
                'file_count': analysis.total_files,
                'symbols': [s.dict() for s in analysis.get_all_symbols()]
            }
            
            await self.client.store_context('bupserena', context_data)
            return True
            
        except Exception as e:
            logger.error(f"Context save failed: {e}")
            return False
```

#### 3.2 Knowledge Graph連携
```python
# src/mcp_adapters/graph_adapter.py
class KnowledgeGraphAdapter:
    """Knowledge Graph MCP連携"""
    
    async def create_project_entities(self, analysis: ProjectAnalysis):
        """プロジェクトエンティティ作成 - Phase 3実装"""
        
        try:
            # プロジェクトノード作成
            project_entity = {
                'name': analysis.project_path.name,
                'type': 'project',
                'path': str(analysis.project_path),
                'analysis_timestamp': analysis.analysis_timestamp.isoformat()
            }
            
            await self.client.create_entity(project_entity)
            
            # ファイルエンティティ作成（段階的）
            for file_analysis in analysis.files:
                await self._create_file_entity(file_analysis, analysis.project_path.name)
                
        except Exception as e:
            logger.error(f"Graph entity creation failed: {e}")
```

### Phase 4: Claude Code統合 (Week 9-10)

#### 4.1 コマンドパーサー実装
```python
# src/claude_integration/command_parser.py
class BupSerenaCommandParser:
    """BupSerena専用コマンドパーサー"""
    
    COMMAND_PATTERNS = {
        'analyze': r'^\[bupserena\]\s+analyze\s+(.+)$',
        'status': r'^\[bupserena\]\s+status$',
        'help': r'^\[bupserena\]\s+help$',
        'quality': r'^\[bupserena\]\s+quality\s+(.+)$',
        'dependencies': r'^\[bupserena\]\s+deps\s+(.+)$'
    }
    
    def parse_command(self, command_str: str) -> Optional[BupSerenaCommand]:
        """コマンド解析 - Phase 4実装"""
        
        for cmd_type, pattern in self.COMMAND_PATTERNS.items():
            match = re.match(pattern, command_str.strip())
            if match:
                return self._create_command(cmd_type, match.groups())
        
        return None
    
    def _create_command(self, cmd_type: str, args: tuple) -> BupSerenaCommand:
        """コマンドオブジェクト生成"""
        
        if cmd_type == 'analyze':
            return AnalyzeCommand(target_path=Path(args[0]))
        elif cmd_type == 'quality':
            return QualityCommand(target_path=Path(args[0]))
        # 他のコマンド
```

#### 4.2 Claude統合インターフェース
```python
# src/claude_integration/claude_interface.py
class ClaudeIntegration:
    """Claude Code統合メインクラス"""
    
    def __init__(self):
        self.parser = BupSerenaCommandParser()
        self.analyzer = ProjectAnalyzer()
        self.formatter = ResultFormatter()
        self.session_manager = SessionManager()
    
    async def handle_bupserena_command(self, command_str: str) -> str:
        """BupSerenaコマンド処理"""
        
        try:
            # コマンド解析
            command = self.parser.parse_command(command_str)
            if not command:
                return self.formatter.format_help()
            
            # セッション管理
            session_id = self.session_manager.get_current_session()
            
            # コマンド実行
            result = await self._execute_command(command, session_id)
            
            # 結果フォーマット
            return self.formatter.format_result(result)
            
        except Exception as e:
            logger.error(f"Command execution failed: {e}")
            return self.formatter.format_error(str(e))
    
    async def _execute_command(self, command: BupSerenaCommand, session_id: str):
        """コマンド実行 - Phase 4実装"""
        
        if isinstance(command, AnalyzeCommand):
            return await self.analyzer.analyze_project(command.target_path)
        elif isinstance(command, QualityCommand):
            return await self.analyzer.analyze_quality(command.target_path)
        # 他のコマンド処理
```

## 実装制約事項

### 1. 技術制約の遵守

#### コード品質制約
```python
# 必須品質基準
QUALITY_CONSTRAINTS = {
    'max_cyclomatic_complexity': 10,
    'max_function_length': 50,
    'max_class_length': 300,
    'min_test_coverage': 80,
    'max_technical_debt_ratio': 0.05
}

# 実装時チェック機能
class QualityConstraintChecker:
    def check_implementation(self, file_path: Path) -> List[ConstraintViolation]:
        """実装時品質チェック"""
        violations = []
        
        # 複雑度チェック
        complexity = self.calculate_complexity(file_path)
        if complexity > QUALITY_CONSTRAINTS['max_cyclomatic_complexity']:
            violations.append(
                ConstraintViolation(
                    type='complexity',
                    message=f"Complexity {complexity} exceeds limit {QUALITY_CONSTRAINTS['max_cyclomatic_complexity']}",
                    file=file_path
                )
            )
        
        return violations
```

#### 段階実装制約
```python
# フェーズごとの機能制限
PHASE_CONSTRAINTS = {
    'phase_1': {
        'allowed_languages': ['python'],
        'max_file_size': '10MB',
        'analysis_depth': 'basic',
        'mcp_integration': False
    },
    'phase_2': {
        'allowed_languages': ['python'],
        'max_file_size': '10MB', 
        'analysis_depth': 'quality_metrics',
        'mcp_integration': False
    },
    'phase_3': {
        'allowed_languages': ['python'],
        'max_file_size': '10MB',
        'analysis_depth': 'full',
        'mcp_integration': True
    }
}

class PhaseConstraintValidator:
    def validate_feature_usage(self, current_phase: str, feature: str) -> bool:
        """フェーズ制約検証"""
        constraints = PHASE_CONSTRAINTS.get(current_phase, {})
        return feature in constraints.get('allowed_features', [])
```

### 2. 非破壊実装原則

#### セーフモード実装
```python
class SafeImplementationManager:
    """安全実装管理"""
    
    def __init__(self):
        self.backup_manager = BackupManager()
        self.rollback_points = []
        
    async def safe_execute(self, operation: Operation) -> OperationResult:
        """安全実行機能"""
        
        # 1. 事前バックアップ
        backup_id = await self.backup_manager.create_backup()
        
        try:
            # 2. 操作実行
            result = await operation.execute()
            
            # 3. 結果検証
            if self.validate_result(result):
                return result
            else:
                # 4. 失敗時ロールバック
                await self.rollback_manager.rollback(backup_id)
                raise SafeExecutionException("Operation validation failed")
                
        except Exception as e:
            # 5. 例外時ロールバック
            await self.rollback_manager.rollback(backup_id)
            raise SafeExecutionException(f"Operation failed: {e}")
```

### 3. テスト駆動実装

#### テストファースト原則
```python
# tests/test_ast_analyzer.py
class TestASTAnalyzer:
    """AST解析器テスト - 実装前作成必須"""
    
    def test_parse_simple_function(self):
        """基本関数解析テスト"""
        source = """
def simple_function(x):
    return x + 1
        """
        
        analyzer = ASTAnalyzer()
        ast_result = analyzer.parse_source(source)
        
        assert ast_result is not None
        symbols = analyzer.extract_basic_symbols(ast_result)
        
        assert len(symbols) == 1
        assert symbols[0].name == 'simple_function'
        assert symbols[0].type == SymbolType.FUNCTION
    
    def test_parse_syntax_error(self):
        """構文エラー処理テスト"""
        source = "def broken_function(:"  # 構文エラー
        
        analyzer = ASTAnalyzer()
        ast_result = analyzer.parse_source(source)
        
        assert ast_result is None  # エラー時はNoneを返す
```

#### 統合テスト設計
```python
# tests/integration/test_full_analysis.py
class TestFullAnalysisWorkflow:
    """完全解析ワークフローテスト"""
    
    @pytest.fixture
    def sample_project(self):
        """テスト用プロジェクト準備"""
        project_dir = Path("tests/fixtures/sample_project")
        return project_dir
    
    async def test_end_to_end_analysis(self, sample_project):
        """エンドツーエンド解析テスト"""
        
        # Phase 1: 基本解析
        analyzer = ProjectAnalyzer()
        result = await analyzer.analyze_project(sample_project)
        
        assert result is not None
        assert result.total_files > 0
        assert len(result.files) == result.total_files
        
        # Phase 2: 品質解析
        quality_analyzer = QualityAnalyzer()
        quality_result = quality_analyzer.analyze_quality(result)
        
        assert quality_result.cyclomatic_complexity >= 0
        
        # Phase 3: MCP統合（MCPが利用可能な場合のみ）
        if self.is_mcp_available():
            mcp_coordinator = MCPCoordinator()
            await mcp_coordinator.save_analysis_context(result)
```

## 実装スケジュール

### Week 1-2: Phase 0 - 基盤準備
- **Day 1-3**: プロジェクト初期化、開発環境構築
- **Day 4-7**: 基本データモデル実装
- **Day 8-10**: テスト基盤構築
- **Day 11-14**: CI/CD パイプライン設定

### Week 3-4: Phase 1 - 基本解析エンジン
- **Day 15-18**: AST解析器実装
- **Day 19-21**: ファイル解析パイプライン
- **Day 22-25**: 基本シンボル抽出機能
- **Day 26-28**: Phase 1統合テスト

### Week 5-6: Phase 2 - 品質解析機能
- **Day 29-32**: 複雑度解析実装
- **Day 33-35**: 品質メトリクス実装
- **Day 36-39**: 品質解析統合
- **Day 40-42**: Phase 2統合テスト

### Week 7-8: Phase 3 - MCP統合層
- **Day 43-46**: Memory Integration連携
- **Day 47-49**: Knowledge Graph連携
- **Day 50-53**: MCP協調システム実装
- **Day 54-56**: Phase 3統合テスト

### Week 9-10: Phase 4 - Claude Code統合
- **Day 57-60**: コマンドパーサー実装
- **Day 61-63**: Claude統合インターフェース
- **Day 64-67**: 対話モード実装
- **Day 68-70**: 最終統合テスト・リリース準備

## 品質保証プロセス

### 1. 段階的品質チェック
```bash
# 各フェーズ完了時必須実行
make quality-check-phase-1
make quality-check-phase-2
make quality-check-phase-3
make quality-check-phase-4

# 品質チェック内容
- 単体テスト実行 (pytest)
- 型チェック (mypy)
- リンター実行 (ruff)
- カバレッジ測定 (coverage)
- 複雑度チェック (radon)
- セキュリティチェック (bandit)
```

### 2. 自動品質ゲート
```yaml
# .github/workflows/quality-gate.yml
name: Quality Gate
on: [push, pull_request]

jobs:
  quality-check:
    steps:
      - name: Run tests
        run: pytest tests/ --cov=src --cov-report=xml
      
      - name: Type check
        run: mypy src/
      
      - name: Lint check
        run: ruff check src/
      
      - name: Complexity check
        run: radon cc src/ -a -nc
      
      - name: Security check
        run: bandit -r src/
      
      - name: Quality gate validation
        run: python scripts/validate_quality_gate.py
```

## リスク管理

### 1. 技術的リスク
- **MCP接続失敗**: フォールバック機能実装
- **大規模ファイル処理**: ストリーミング処理実装
- **メモリ使用量**: 段階的処理によるメモリ管理
- **パフォーマンス**: 並列処理とキャッシュ活用

### 2. 実装リスク
- **複雑度増加**: 段階実装による複雑度制御
- **依存関係**: 最小限の依存関係維持
- **互換性**: バージョン管理とマイグレーション対応
- **保守性**: 包括的文書化と詳細なログ出力

### 3. 統合リスク
- **Claude Code変更**: インターフェース抽象化
- **MCP仕様変更**: アダプターパターンによる分離
- **Python バージョン**: 複数バージョン対応テスト
- **プラットフォーム依存**: クロスプラットフォームテスト

## 成功基準

### Phase 0 完了基準
- [ ] プロジェクト構造確立
- [ ] 基本テスト実行成功
- [ ] CI/CD パイプライン稼働
- [ ] 品質チェック自動化

### Phase 1 完了基準
- [ ] Python ファイル解析成功
- [ ] 基本シンボル抽出機能動作
- [ ] エラーハンドリング正常動作
- [ ] パフォーマンステストパス

### Phase 2 完了基準
- [ ] 複雑度解析正常動作
- [ ] 品質メトリクス算出機能動作
- [ ] 品質レポート生成機能動作
- [ ] 統合テストパス

### Phase 3 完了基準
- [ ] MCP接続確立機能動作
- [ ] Memory Integration保存機能動作
- [ ] Knowledge Graph作成機能動作
- [ ] MCP協調処理正常動作

### Phase 4 完了基準
- [ ] Claude Codeコマンド解析動作
- [ ] 対話モード正常動作
- [ ] 結果フォーマット機能動作
- [ ] エンドツーエンドテストパス

---

**最終更新**: 2025-01-15  
**承認**: 実装計画承認待ち  
**次ステップ**: Phase 0実装開始