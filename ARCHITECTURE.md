# BupSerena システム設計書

**バージョン**: v1.0.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15

## 設計概要

BupSerenaは、Serenaの代替として機能するMCP協調型コード解析システムです。モジュラー設計により段階的実装を可能にし、Claude Code環境との自然な統合を実現します。

## アーキテクチャ原則

### 1. 協調システム設計
```
[Claude Code] ←→ [BupSerena Core] ←→ [MCP Layer] ←→ [Multiple MCPs]
     ↑                 ↑                  ↑              ↑
  対話UI         解析エンジン        協調制御        専門機能
```

### 2. 段階的拡張性
- **Phase-based Development**: 段階的機能追加
- **Modular Components**: 独立モジュール設計
- **Interface Abstraction**: 抽象化による拡張性
- **Backward Compatibility**: 下位互換性保証

### 3. 制約条件遵守
- **Non-Destructive**: 既存コードへの影響最小化
- **Safe Implementation**: 段階的検証による安全実装
- **Quality First**: 正確性優先の設計判断
- **Maintainability**: 保守性重視の構造

## システムコンポーネント

### Core Layer - 核心機能層

#### 1. Analysis Engine (`src/core/analysis_engine.py`)
```python
class AnalysisEngine:
    """メイン解析エンジン"""
    
    def __init__(self):
        self.ast_analyzer = ASTAnalyzer()
        self.dependency_analyzer = DependencyAnalyzer()
        self.metrics_calculator = MetricsCalculator()
        self.risk_detector = RiskDetector()
    
    async def analyze_project(self, path: Path) -> ProjectAnalysis:
        """プロジェクト全体解析"""
        
    async def analyze_file(self, file_path: Path) -> FileAnalysis:
        """単一ファイル解析"""
        
    async def analyze_symbol(self, symbol: str) -> SymbolAnalysis:
        """シンボル解析"""
```

#### 2. MCP Coordinator (`src/core/mcp_coordinator.py`)
```python
class MCPCoordinator:
    """MCP間の協調制御"""
    
    def __init__(self):
        self.memory_client = MemoryIntegrationClient()
        self.graph_client = KnowledgeGraphClient()
        self.st_client = SequentialThinkingClient()
        self.zen_client = ZenConsensusClient()
    
    async def coordinate_analysis(self, task: AnalysisTask) -> CoordinatedResult:
        """複数MCP協調解析"""
        
    async def save_context(self, context: ProjectContext):
        """コンテキスト永続化"""
        
    async def load_context(self, project_id: str) -> ProjectContext:
        """コンテキスト復元"""
```

#### 3. State Manager (`src/core/state_manager.py`)
```python
class StateManager:
    """状態管理システム"""
    
    def __init__(self):
        self.current_context = None
        self.analysis_history = []
        self.session_state = {}
    
    async def save_state(self, state: SystemState):
        """状態保存"""
        
    async def load_state(self, session_id: str) -> SystemState:
        """状態復元"""
        
    def get_current_context(self) -> ProjectContext:
        """現在のコンテキスト取得"""
```

### Analyzer Layer - 解析機能層

#### 1. AST Analyzer (`src/analyzers/ast_analyzer.py`)
```python
class ASTAnalyzer:
    """抽象構文木解析器"""
    
    def analyze_structure(self, source_code: str) -> ASTStructure:
        """構造解析"""
        
    def extract_symbols(self, ast_node) -> List[Symbol]:
        """シンボル抽出"""
        
    def calculate_complexity(self, ast_node) -> ComplexityMetrics:
        """複雑度計算"""
```

#### 2. Dependency Analyzer (`src/analyzers/dependency_analyzer.py`)
```python
class DependencyAnalyzer:
    """依存関係解析器"""
    
    def analyze_imports(self, file_path: Path) -> ImportGraph:
        """インポート関係分析"""
        
    def analyze_function_calls(self, ast_node) -> CallGraph:
        """関数呼び出し分析"""
        
    def analyze_class_hierarchy(self, classes: List[Class]) -> HierarchyGraph:
        """クラス階層分析"""
```

#### 3. Quality Analyzer (`src/analyzers/quality_analyzer.py`)
```python
class QualityAnalyzer:
    """品質解析器"""
    
    def analyze_metrics(self, code: str) -> QualityMetrics:
        """品質メトリクス算出"""
        
    def detect_code_smells(self, ast_node) -> List[CodeSmell]:
        """コードスメル検出"""
        
    def suggest_improvements(self, analysis: Analysis) -> List[Improvement]:
        """改善提案"""
```

### MCP Adapter Layer - MCP連携層

#### 1. Memory Integration Adapter (`src/mcp_adapters/memory_adapter.py`)
```python
class MemoryIntegrationAdapter:
    """Memory Integration MCP連携"""
    
    async def save_project_context(self, context: ProjectContext):
        """プロジェクトコンテキスト保存"""
        
    async def query_project_history(self, project_id: str) -> ProjectHistory:
        """プロジェクト履歴クエリ"""
        
    async def store_analysis_results(self, results: AnalysisResults):
        """解析結果保存"""
```

#### 2. Knowledge Graph Adapter (`src/mcp_adapters/graph_adapter.py`)
```python
class KnowledgeGraphAdapter:
    """Knowledge Graph MCP連携"""
    
    async def create_symbol_entities(self, symbols: List[Symbol]):
        """シンボルエンティティ作成"""
        
    async def create_dependency_relations(self, deps: DependencyGraph):
        """依存関係リレーション作成"""
        
    async def query_related_symbols(self, symbol: str) -> List[Symbol]:
        """関連シンボルクエリ"""
```

#### 3. Sequential Thinking Adapter (`src/mcp_adapters/st_adapter.py`)
```python
class SequentialThinkingAdapter:
    """Sequential Thinking MCP連携"""
    
    async def request_analysis(self, prompt: str) -> STAnalysis:
        """段階的分析要求"""
        
    async def verify_implementation(self, code: str) -> STVerification:
        """実装検証要求"""
        
    async def request_refactoring_plan(self, analysis: Analysis) -> RefactoringPlan:
        """リファクタリング計画要求"""
```

#### 4. Zen Consensus Adapter (`src/mcp_adapters/zen_adapter.py`)
```python
class ZenConsensusAdapter:
    """Zen Consensus MCP連携"""
    
    async def request_consensus(self, question: str, models: List[str]) -> Consensus:
        """合議制判定要求"""
        
    async def validate_architecture(self, design: ArchitectureDesign) -> Validation:
        """アーキテクチャ検証"""
        
    async def evaluate_implementation(self, impl: Implementation) -> Evaluation:
        """実装評価"""
```

### Claude Integration Layer - Claude Code統合層

#### 1. Claude Interface (`src/claude_integration/claude_interface.py`)
```python
class ClaudeInterface:
    """Claude Code統合インターフェース"""
    
    def __init__(self):
        self.command_parser = CommandParser()
        self.result_formatter = ResultFormatter()
        self.session_manager = SessionManager()
    
    async def handle_command(self, command: str) -> Response:
        """コマンド処理"""
        
    def format_analysis_result(self, result: AnalysisResult) -> str:
        """解析結果フォーマット"""
        
    async def interactive_session(self):
        """対話セッション"""
```

#### 2. Command Parser (`src/claude_integration/command_parser.py`)
```python
class CommandParser:
    """コマンド解析器"""
    
    COMMANDS = {
        'analyze': AnalyzeCommand,
        'refactor': RefactorCommand,
        'dependency': DependencyCommand,
        'quality': QualityCommand,
        'help': HelpCommand
    }
    
    def parse(self, command_str: str) -> Command:
        """コマンド解析"""
        
    def validate(self, command: Command) -> ValidationResult:
        """コマンド検証"""
```

#### 3. Result Formatter (`src/claude_integration/result_formatter.py`)
```python
class ResultFormatter:
    """結果フォーマッター"""
    
    def format_analysis(self, analysis: Analysis) -> str:
        """解析結果フォーマット"""
        
    def format_recommendations(self, recs: List[Recommendation]) -> str:
        """推奨事項フォーマット"""
        
    def format_dependency_graph(self, graph: DependencyGraph) -> str:
        """依存関係グラフフォーマット"""
```

## データモデル

### 1. プロジェクト解析結果 (`src/models/analysis_models.py`)
```python
@dataclass
class ProjectAnalysis:
    """プロジェクト解析結果"""
    project_path: Path
    total_files: int
    total_lines: int
    complexity_score: float
    quality_score: float
    risk_level: RiskLevel
    files: List[FileAnalysis]
    dependencies: DependencyGraph
    recommendations: List[Recommendation]
    timestamp: datetime

@dataclass
class FileAnalysis:
    """ファイル解析結果"""
    file_path: Path
    language: str
    lines_of_code: int
    complexity_metrics: ComplexityMetrics
    symbols: List[Symbol]
    imports: List[Import]
    issues: List[Issue]
    quality_score: float

@dataclass
class Symbol:
    """シンボル情報"""
    name: str
    type: SymbolType
    location: Location
    complexity: int
    dependencies: List[str]
    usage_count: int
```

### 2. 品質メトリクス (`src/models/quality_models.py`)
```python
@dataclass
class QualityMetrics:
    """品質メトリクス"""
    cyclomatic_complexity: float
    cognitive_complexity: float
    maintainability_index: float
    technical_debt_ratio: float
    test_coverage: float
    code_duplication: float

@dataclass
class CodeSmell:
    """コードスメル"""
    type: SmellType
    severity: Severity
    location: Location
    description: str
    suggestion: str
```

### 3. 依存関係モデル (`src/models/dependency_models.py`)
```python
@dataclass
class DependencyGraph:
    """依存関係グラフ"""
    nodes: Dict[str, DependencyNode]
    edges: List[DependencyEdge]
    cycles: List[DependencyCycle]
    metrics: DependencyMetrics

@dataclass
class DependencyNode:
    """依存関係ノード"""
    id: str
    type: NodeType
    path: Path
    incoming_count: int
    outgoing_count: int
    centrality_score: float
```

## 設定システム

### 1. 基本設定 (`config/default.yml`)
```yaml
# BupSerena設定ファイル
analysis:
  max_file_size: 10MB
  timeout: 300
  depth_limit: 10
  parallel_jobs: 4

quality:
  complexity_threshold: 10
  maintainability_threshold: 80
  smell_sensitivity: medium

mcp:
  memory_integration:
    enabled: true
    timeout: 30
  knowledge_graph:
    enabled: true
    batch_size: 100
  sequential_thinking:
    enabled: true
    model: claude-3.5-sonnet
  zen_consensus:
    enabled: false
    models: [claude-3.5-sonnet, gpt-4]

claude_integration:
  interactive_mode: true
  auto_save: true
  format: detailed
```

### 2. プロジェクト固有設定 (`config/project_overrides.yml`)
```yaml
# プロジェクト別設定上書き
overrides:
  qualitygate:
    quality:
      complexity_threshold: 8
      smell_sensitivity: high
  
  techbridge:
    analysis:
      parallel_jobs: 2
      depth_limit: 5
```

## データフロー

### 1. 基本解析フロー
```
[Input: Project Path] 
    ↓
[File Discovery & Filtering]
    ↓
[Parallel AST Analysis]
    ↓
[Dependency Graph Construction]
    ↓
[Quality Metrics Calculation]
    ↓
[Risk Assessment]
    ↓
[MCP Coordination]
    ↓
[Result Aggregation]
    ↓
[Format & Present Results]
```

### 2. MCP協調フロー
```
[Analysis Request]
    ↓
[Memory: Load Context] → [Graph: Query Relations] 
    ↓                         ↓
[ST: Deep Analysis]    [Zen: Consensus Validation]
    ↓                         ↓
[Result Synthesis] ← [Cross-Validation]
    ↓
[Memory: Store Results & Context]
```

## エラーハンドリング

### 1. 段階的フォールバック
```python
class AnalysisStrategy:
    """解析戦略"""
    
    FALLBACK_CHAIN = [
        FullAnalysisStrategy,      # 完全解析
        PartialAnalysisStrategy,   # 部分解析
        BasicAnalysisStrategy,     # 基本解析
        CacheOnlyStrategy          # キャッシュのみ
    ]
    
    async def execute(self, project_path: Path) -> AnalysisResult:
        """フォールバック付き実行"""
        for strategy in self.FALLBACK_CHAIN:
            try:
                return await strategy().analyze(project_path)
            except Exception as e:
                logging.warning(f"Strategy {strategy} failed: {e}")
                continue
        
        raise AnalysisFailedException("All strategies failed")
```

### 2. MCP接続エラー対応
```python
class MCPFailoverManager:
    """MCP失敗時対応管理"""
    
    def __init__(self):
        self.circuit_breakers = {}
        self.fallback_cache = {}
    
    async def execute_with_fallback(self, mcp_name: str, operation: str, **kwargs):
        """フォールバック付きMCP実行"""
        try:
            return await self.execute_mcp_operation(mcp_name, operation, **kwargs)
        except MCPConnectionError:
            return self.get_cached_result(mcp_name, operation, **kwargs)
        except Exception as e:
            logging.error(f"MCP {mcp_name} operation {operation} failed: {e}")
            return None
```

## パフォーマンス設計

### 1. 並列処理
```python
class ParallelAnalyzer:
    """並列解析器"""
    
    def __init__(self, max_workers: int = 4):
        self.max_workers = max_workers
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
    
    async def analyze_files_parallel(self, files: List[Path]) -> List[FileAnalysis]:
        """並列ファイル解析"""
        tasks = [self.analyze_single_file(file) for file in files]
        return await asyncio.gather(*tasks, return_exceptions=True)
```

### 2. キャッシュシステム
```python
class AnalysisCache:
    """解析結果キャッシュ"""
    
    def __init__(self):
        self.file_cache = {}
        self.project_cache = {}
        self.ttl = 3600  # 1時間
    
    def get_file_analysis(self, file_path: Path, file_hash: str) -> Optional[FileAnalysis]:
        """ファイル解析結果取得"""
        
    def store_file_analysis(self, file_path: Path, file_hash: str, analysis: FileAnalysis):
        """ファイル解析結果保存"""
```

## セキュリティ考慮事項

### 1. 入力検証
- ファイルパスの検証とサニタイゼーション
- プロジェクトサイズ制限
- 実行時間制限
- リソース使用量監視

### 2. データ保護
- 機密情報の検出と除外
- 個人情報の匿名化
- セキュアな一時ファイル処理
- メモリ内データの適切な削除

## 拡張性設計

### 1. プラグインシステム
```python
class PluginManager:
    """プラグイン管理"""
    
    def __init__(self):
        self.analyzers = {}
        self.formatters = {}
        self.exporters = {}
    
    def register_analyzer(self, name: str, analyzer: BaseAnalyzer):
        """解析器登録"""
        
    def register_formatter(self, name: str, formatter: BaseFormatter):
        """フォーマッター登録"""
```

### 2. カスタムMCPサポート
```python
class CustomMCPAdapter:
    """カスタムMCPアダプター"""
    
    def __init__(self, mcp_config: MCPConfig):
        self.config = mcp_config
        self.client = self.create_client()
    
    async def execute_custom_operation(self, operation: str, params: dict):
        """カスタムオペレーション実行"""
```

---

**最終更新**: 2025-01-15  
**レビュー**: システム設計完了  
**次ステップ**: 実装計画書作成