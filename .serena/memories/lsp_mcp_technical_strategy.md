# LSP-MCP統合技術的実装戦略

## アーキテクチャ核心設計

### 1. 統合通信プロトコル設計

#### MCP通信レイヤー
```python
# src/bupserena/mcp/transport.py
class TransportManager:
    """MCP通信トランスポート統合管理"""
    
    async def create_stdio_connection(self, command: List[str]) -> McpConnection
    async def create_websocket_connection(self, url: str) -> McpConnection
    async def create_sse_connection(self, url: str) -> McpConnection

# src/bupserena/mcp/protocol.py
class McpMessage(BaseModel):
    """MCP JSON-RPC 2.0メッセージ"""
    jsonrpc: str = "2.0"
    id: Optional[Union[str, int]] = None
    method: Optional[str] = None
    params: Optional[Dict[str, Any]] = None
    result: Optional[Any] = None
    error: Optional[Dict[str, Any]] = None

class McpClient:
    """非同期MCPクライアント基盤"""
    
    async def initialize(self, server_info: ServerInfo) -> InitResult
    async def call_tool(self, name: str, arguments: Dict[str, Any]) -> ToolResult
    async def list_tools(self) -> List[Tool]
    async def subscribe_notifications(self, callback: Callable) -> None
```

#### LSP統合インターフェース
```python
# src/bupserena/lsp/backends.py
class JediLspBackend(ILspBackend):
    """Jedi LSPサーバー統合"""
    
    def __init__(self, workspace_path: str):
        self.jedi_project = jedi.Project(workspace_path)
    
    async def analyze_symbols(self, file_path: str) -> List[Symbol]:
        """Jediベースシンボル解析"""
        script = jedi.Script(path=file_path, project=self.jedi_project)
        names = script.get_names(all_scopes=True)
        return [self._convert_jedi_name(name) for name in names]
    
    async def get_references(self, location: Location) -> List[Location]:
        """参照検索"""
        script = jedi.Script(path=location.file_path, project=self.jedi_project)
        refs = script.get_references(
            line=location.line_number, 
            column=location.column_number
        )
        return [self._convert_jedi_reference(ref) for ref in refs]

class PyLspBackend(ILspBackend):
    """Python LSP Server統合"""
    
    def __init__(self, workspace_path: str):
        self.workspace_path = workspace_path
        self.lsp_client = None
    
    async def initialize(self, workspace_path: str) -> None:
        """LSPサーバー初期化"""
        self.lsp_client = await LSPClient.create(
            server_command=["pylsp"],
            workspace_uri=f"file://{workspace_path}"
        )
        
    async def analyze_symbols(self, file_path: str) -> List[Symbol]:
        """LSPベースシンボル解析"""
        document_symbols = await self.lsp_client.text_document_document_symbol(
            text_document={"uri": f"file://{file_path}"}
        )
        return [self._convert_lsp_symbol(sym) for sym in document_symbols]
```

### 2. オーケストレーション層設計

#### 協調分析エンジン
```python
# src/bupserena/orchestration/analyzer.py
class HybridAnalysisEngine:
    """LSP+MCP協調分析エンジン"""
    
    def __init__(self, config: AnalysisConfig):
        self.lsp_backends: List[ILspBackend] = []
        self.mcp_clients: Dict[str, McpClient] = {}
        self.config = config
    
    async def comprehensive_analysis(self, target: AnalysisTarget) -> AnalysisResult:
        """包括的分析実行"""
        
        # 1. 並列LSP分析
        lsp_tasks = [
            backend.analyze_symbols(target.file_path) 
            for backend in self.lsp_backends
        ]
        lsp_results = await asyncio.gather(*lsp_tasks, return_exceptions=True)
        
        # 2. MCP拡張分析
        mcp_tasks = []
        if "serena" in self.mcp_clients:
            mcp_tasks.append(
                self.mcp_clients["serena"].call_tool(
                    "get_symbols_overview", 
                    {"relative_path": target.file_path}
                )
            )
        
        if "knowledge-graph" in self.mcp_clients:
            mcp_tasks.append(
                self.mcp_clients["knowledge-graph"].call_tool(
                    "search_nodes",
                    {"query": f"file:{target.file_path}"}
                )
            )
        
        mcp_results = await asyncio.gather(*mcp_tasks, return_exceptions=True)
        
        # 3. 結果統合
        return self._synthesize_results(lsp_results, mcp_results, target)
    
    def _synthesize_results(self, lsp_results: List, mcp_results: List, target: AnalysisTarget) -> AnalysisResult:
        """LSPとMCP結果の統合"""
        
        all_symbols = []
        quality_issues = []
        relationships = []
        
        # LSP結果マージ
        for result in lsp_results:
            if isinstance(result, Exception):
                continue
            all_symbols.extend(result)
        
        # MCP結果統合
        for result in mcp_results:
            if isinstance(result, Exception):
                continue
            # Serena結果処理
            if 'symbols' in result:
                enhanced_symbols = self._enhance_symbols_with_mcp(result['symbols'])
                all_symbols.extend(enhanced_symbols)
        
        # 重複除去と統合
        unified_symbols = self._deduplicate_symbols(all_symbols)
        
        return AnalysisResult(
            target=target,
            symbols=unified_symbols,
            quality_issues=quality_issues,
            relationships=relationships,
            metadata={
                "lsp_backends_used": len([r for r in lsp_results if not isinstance(r, Exception)]),
                "mcp_clients_used": len([r for r in mcp_results if not isinstance(r, Exception)]),
                "analysis_timestamp": datetime.utcnow().isoformat()
            }
        )
```

#### バックアップ統合システム
```python
# src/bupserena/backup/integration.py
class BackupIntegrationManager:
    """バックアップシステム統合管理"""
    
    def __init__(self, config: BackupConfig):
        self.config = config
        self.file_monitor = FileChangeMonitor()
        self.backup_scheduler = BackupScheduler()
    
    async def monitor_changes(self, project_path: str) -> None:
        """ファイル変更監視とトリガーバックアップ"""
        
        async for change in self.file_monitor.watch(project_path):
            if self._should_trigger_backup(change):
                await self.trigger_backup(change.file_path)
    
    async def trigger_backup(self, file_path: str) -> BackupResult:
        """MCP経由でバックアップトリガー"""
        
        if "memory-integration" in self.mcp_clients:
            # MIS Memory Integration経由でバックアップ
            result = await self.mcp_clients["memory-integration"].call_tool(
                "save_context",
                {
                    "context": {
                        "file_path": file_path,
                        "change_type": "modification",
                        "timestamp": datetime.utcnow().isoformat()
                    },
                    "tags": ["bupserena", "auto-backup"]
                }
            )
            return BackupResult.from_mcp_result(result)
        
        # フォールバック：ローカルバックアップ
        return await self._local_backup(file_path)
```

### 3. 柔軟性・拡張性フレームワーク

#### プラグインシステム
```python
# src/bupserena/plugins/base.py
class PluginInterface(Protocol):
    """プラグインインターフェース"""
    
    name: str
    version: str
    
    async def initialize(self, context: PluginContext) -> None: ...
    async def process(self, data: Any) -> Any: ...
    async def cleanup(self) -> None: ...

class PluginManager:
    """プラグイン管理システム"""
    
    def __init__(self):
        self.plugins: Dict[str, PluginInterface] = {}
    
    async def load_plugin(self, plugin_path: str) -> None:
        """プラグイン動的ロード"""
        spec = importlib.util.spec_from_file_location("plugin", plugin_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        plugin = module.create_plugin()
        await plugin.initialize(self._create_context())
        self.plugins[plugin.name] = plugin
    
    async def execute_plugin(self, name: str, data: Any) -> Any:
        """プラグイン実行"""
        if name not in self.plugins:
            raise PluginNotFoundError(f"Plugin {name} not found")
        
        return await self.plugins[name].process(data)
```

#### 設定可能ワークフロー
```python
# src/bupserena/workflows/definition.py
@dataclass
class WorkflowStep:
    name: str
    type: Literal["lsp", "mcp", "plugin", "condition"]
    parameters: Dict[str, Any]
    conditions: Optional[List[str]] = None
    timeout: Optional[int] = None

@dataclass
class WorkflowDefinition:
    name: str
    description: str
    steps: List[WorkflowStep]
    parallel_execution: bool = False
    error_handling: Literal["stop", "continue", "retry"] = "stop"

class WorkflowEngine:
    """設定可能ワークフロー実行エンジン"""
    
    async def execute_workflow(self, definition: WorkflowDefinition, context: Dict[str, Any]) -> WorkflowResult:
        """ワークフロー実行"""
        
        if definition.parallel_execution:
            return await self._execute_parallel(definition, context)
        else:
            return await self._execute_sequential(definition, context)
    
    async def _execute_step(self, step: WorkflowStep, context: Dict[str, Any]) -> StepResult:
        """ワークフローステップ実行"""
        
        if not self._check_conditions(step.conditions, context):
            return StepResult.skipped(step.name)
        
        try:
            if step.type == "lsp":
                return await self._execute_lsp_step(step, context)
            elif step.type == "mcp":
                return await self._execute_mcp_step(step, context)
            elif step.type == "plugin":
                return await self._execute_plugin_step(step, context)
            else:
                raise UnsupportedStepTypeError(f"Step type {step.type} not supported")
                
        except Exception as e:
            return StepResult.error(step.name, str(e))
```

## 技術的債務最小化戦略

### 1. 段階的マイグレーション
```python
# 既存システムとの互換性維持
class LegacyCompatibilityLayer:
    """既存システム互換性レイヤー"""
    
    def __init__(self, legacy_analyzer, new_orchestrator):
        self.legacy = legacy_analyzer
        self.new = new_orchestrator
        self.migration_mode = "hybrid"  # legacy, hybrid, new
    
    async def analyze(self, target: AnalysisTarget) -> AnalysisResult:
        """マイグレーションモード対応分析"""
        
        if self.migration_mode == "legacy":
            return await self.legacy.analyze(target)
        elif self.migration_mode == "new":
            return await self.new.comprehensive_analysis(target)
        else:  # hybrid
            legacy_result = await self.legacy.analyze(target)
            new_result = await self.new.comprehensive_analysis(target)
            return self._merge_results(legacy_result, new_result)
```

### 2. 設定ベース機能切り替え
```yaml
# config/features.yml
features:
  lsp_integration:
    enabled: true
    backends: ["jedi", "pylsp"]
    fallback_enabled: true
    
  mcp_integration:
    enabled: true
    servers: ["serena", "memory-integration", "knowledge-graph"]
    timeout_seconds: 30
    retry_count: 3
    
  backup_integration:
    enabled: true
    auto_trigger: true
    monitoring_enabled: true
    
  workflow_engine:
    enabled: false  # Phase 4で有効化
    plugin_system: false
```

### 3. 品質保証継続
```python
# tests/quality/integration_test.py
class LspMcpIntegrationTest:
    """LSP-MCP統合品質テスト"""
    
    async def test_comprehensive_analysis_quality(self):
        """包括的分析の品質確認"""
        
        # テスト対象ファイル
        test_file = "tests/fixtures/complex_module.py"
        
        # LSP単体分析
        lsp_result = await self.lsp_backend.analyze_symbols(test_file)
        
        # MCP単体分析
        mcp_result = await self.mcp_client.call_tool("serena", "get_symbols_overview", {"relative_path": test_file})
        
        # 統合分析
        integrated_result = await self.orchestrator.comprehensive_analysis(AnalysisTarget(file_path=test_file))
        
        # 品質検証
        assert len(integrated_result.symbols) >= len(lsp_result)  # 情報量向上
        assert integrated_result.metadata["lsp_backends_used"] > 0  # LSP使用確認
        assert integrated_result.metadata["mcp_clients_used"] > 0   # MCP使用確認
        
        # パフォーマンス検証
        analysis_time = integrated_result.metadata.get("analysis_duration")
        assert analysis_time < 5.0  # 5秒以内での分析完了
```

## 実装優先順位とマイルストーン

### Phase 1実装優先順位
1. **Week 1**: AsyncIO MCP基盤
   - `McpClient`基本実装
   - `TransportManager`実装
   - 非同期テスト基盤構築

2. **Week 2**: Serena MCP統合
   - `SerenaClient`実装
   - シンボル解析統合
   - 統合テスト実装

3. **Week 3**: 品質保証・統合
   - 包括的テストスイート完成
   - QualityGate監査対応
   - Handover.md更新

### 技術リスク軽減優先順位
1. **非同期処理複雑化** → 豊富なテストケース + timeout設定
2. **MCP通信安定性** → リトライ機能 + 接続監視
3. **LSP互換性** → 複数バックエンド + フォールバック
4. **パフォーマンス** → プロファイリング + 最適化

---
**技術設計完了**: 2025-08-17
**実装可能性**: 高（段階的アプローチ）
**技術的債務リスク**: 低（互換性レイヤー活用）
**品質保証**: TDD継続 + 継続的監査