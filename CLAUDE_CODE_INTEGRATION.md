# BupSerena Claude Code統合仕様書

**バージョン**: v1.0.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15

## 統合概要

BupSerenaは、Claude Code環境内でネイティブな対話モードを提供し、Serenaの代替機能として完全に統合されたコード解析・支援システムとして動作します。本文書は、その統合仕様を詳述します。

## 統合アーキテクチャ

### 1. 統合レベル設計

```
Claude Code CLI Environment
├── [Native Commands]
├── [MCP Servers] ← 既存MCPサーバー群
├── [BupSerena Integration Layer] ← 新規統合層
│   ├── Command Parser
│   ├── Session Manager  
│   ├── Result Formatter
│   └── MCP Coordinator
└── [BupSerena Core] ← コア機能群
    ├── Analysis Engine
    ├── Quality Analyzer
    └── Dependency Tracker
```

### 2. 統合モード

#### Mode 1: コマンドモード
```bash
# Claude Code内での直接コマンド実行
[bupserena] analyze ./src
[bupserena] quality report --detailed  
[bupserena] deps visualize
[bupserena] refactor suggestions
```

#### Mode 2: 対話モード
```bash
# インタラクティブセッション開始
[bupserena] interactive

# 対話セッション内でのコマンド
> analyze current project
> show quality metrics  
> suggest improvements for high complexity functions
> export dependency graph
```

#### Mode 3: 自動統合モード
```bash
# Claude Codeのフックシステムと連携
# ファイル編集後の自動品質チェック
# プロジェクト切り替え時の自動解析
# リアルタイムな品質フィードバック
```

## コマンド仕様

### 1. 基本コマンド構文

#### 解析系コマンド
```bash
# プロジェクト解析
[bupserena] analyze <target_path> [options]
  Options:
    --deep          深度解析モード
    --fast          高速解析モード
    --cache-only    キャッシュのみ利用
    --output=json   出力形式指定
    --filter=python ファイルタイプフィルター

# 品質解析
[bupserena] quality <target_path> [options]
  Options:
    --metrics       メトリクス詳細表示
    --threshold=8   複雑度閾値設定
    --report        レポート生成
    --export=csv    結果エクスポート

# 依存関係解析
[bupserena] deps <target_path> [options]
  Options:
    --visualize     依存関係グラフ表示
    --cycles        循環依存検出
    --depth=3       解析深度設定
    --format=dot    出力形式指定
```

#### 操作系コマンド
```bash
# セッション管理
[bupserena] session [command]
  Commands:
    start          セッション開始
    status         現在のセッション状況
    save [name]    セッション保存
    load [name]    セッション復元
    history        セッション履歴

# 設定管理
[bupserena] config [command]
  Commands:
    show           現在の設定表示
    set <key=val>  設定値変更
    reset          デフォルト設定復元
    export         設定エクスポート
```

#### ヘルプ・情報系コマンド
```bash
# ヘルプ
[bupserena] help [command]      # 汎用ヘルプまたは特定コマンドヘルプ
[bupserena] version             # バージョン情報
[bupserena] status              # システム状況
[bupserena] examples            # 使用例表示
```

### 2. コマンド解析実装

```python
# src/claude_integration/command_parser.py
class BupSerenaCommandParser:
    """BupSerena専用コマンドパーサー"""
    
    COMMAND_REGISTRY = {
        'analyze': {
            'handler': AnalyzeCommandHandler,
            'aliases': ['analysis', 'scan'],
            'args': ['target_path'],
            'options': ['deep', 'fast', 'cache-only', 'output', 'filter'],
            'description': 'Analyze project or files for structure and quality'
        },
        'quality': {
            'handler': QualityCommandHandler,
            'aliases': ['qual', 'q'],
            'args': ['target_path'],
            'options': ['metrics', 'threshold', 'report', 'export'],
            'description': 'Analyze code quality and metrics'
        },
        'deps': {
            'handler': DependencyCommandHandler,
            'aliases': ['dependencies', 'dep'],
            'args': ['target_path'],
            'options': ['visualize', 'cycles', 'depth', 'format'],
            'description': 'Analyze and visualize dependencies'
        },
        'session': {
            'handler': SessionCommandHandler,
            'aliases': ['sess'],
            'args': ['command'],
            'options': [],
            'description': 'Manage analysis sessions'
        }
    }
    
    def parse_command_line(self, command_line: str) -> Optional[ParsedCommand]:
        """コマンドライン解析"""
        
        # [bupserena] プレフィックスチェック
        if not command_line.strip().startswith('[bupserena]'):
            return None
        
        # プレフィックス除去
        clean_command = command_line.replace('[bupserena]', '').strip()
        
        # 字句解析
        tokens = self._tokenize(clean_command)
        if not tokens:
            return self._create_help_command()
        
        # コマンド識別
        command_name = tokens[0].lower()
        command_info = self._find_command(command_name)
        
        if not command_info:
            return self._create_error_command(f"Unknown command: {command_name}")
        
        # 引数・オプション解析
        args, options = self._parse_args_options(tokens[1:], command_info)
        
        return ParsedCommand(
            command=command_name,
            handler=command_info['handler'],
            args=args,
            options=options,
            raw_command=command_line
        )
    
    def _tokenize(self, command_str: str) -> List[str]:
        """トークン分解"""
        # シェルライクなトークン分解
        import shlex
        try:
            return shlex.split(command_str)
        except ValueError as e:
            logger.warning(f"Token parsing error: {e}")
            return command_str.split()
    
    def _find_command(self, command_name: str) -> Optional[dict]:
        """コマンド検索"""
        # 直接マッチ
        if command_name in self.COMMAND_REGISTRY:
            return self.COMMAND_REGISTRY[command_name]
        
        # エイリアス検索
        for cmd, info in self.COMMAND_REGISTRY.items():
            if command_name in info.get('aliases', []):
                return info
        
        return None
```

## 結果表示仕様

### 1. 出力フォーマット

#### 標準出力形式
```
🔍 BupSerena Analysis Results
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📁 Project: /path/to/project
📊 Files: 45 analyzed (2 skipped)
⏱️  Duration: 2.3 seconds

📈 Quality Metrics:
┌─────────────────────┬──────────┬──────────┐
│ Metric              │ Value    │ Status   │
├─────────────────────┼──────────┼──────────┤
│ Avg Complexity      │ 6.2      │ ✅ Good   │
│ Max Complexity      │ 15       │ ⚠️  High  │
│ Lines of Code       │ 12,450   │ ℹ️  Info  │
│ Technical Debt      │ 2.3h     │ ✅ Low    │
└─────────────────────┴──────────┴──────────┘

🎯 Key Findings:
  • 3 functions exceed complexity threshold (>10)
  • 1 potential code smell detected
  • Dependencies are well-structured
  
🛠️  Recommendations:
  1. Refactor calculate_metrics() in utils.py (complexity: 15)
  2. Extract duplicate code in handlers.py
  3. Consider breaking down large classes

💾 Session saved as: analysis_20250115_143022
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

#### JSON出力形式
```json
{
  "bupserena_analysis": {
    "metadata": {
      "version": "1.0.0",
      "timestamp": "2025-01-15T14:30:22.123Z",
      "project_path": "/path/to/project",
      "analysis_duration": 2.34,
      "session_id": "analysis_20250115_143022"
    },
    "summary": {
      "total_files": 45,
      "analyzed_files": 43,
      "skipped_files": 2,
      "total_lines": 12450,
      "avg_complexity": 6.2,
      "max_complexity": 15
    },
    "quality_metrics": {
      "cyclomatic_complexity": {
        "average": 6.2,
        "maximum": 15,
        "threshold": 10,
        "violations": 3
      },
      "maintainability_index": 78.5,
      "technical_debt_hours": 2.3,
      "code_duplication_ratio": 0.05
    },
    "findings": [
      {
        "type": "high_complexity",
        "severity": "warning",
        "file": "src/utils.py",
        "function": "calculate_metrics",
        "line": 45,
        "complexity": 15,
        "message": "Function exceeds complexity threshold"
      }
    ],
    "recommendations": [
      {
        "type": "refactor",
        "priority": "high",
        "description": "Refactor calculate_metrics() function",
        "file": "src/utils.py",
        "line": 45,
        "effort_estimate": "30 minutes"
      }
    ],
    "dependencies": {
      "total_modules": 23,
      "external_dependencies": 12,
      "circular_dependencies": 0,
      "dependency_depth": 4
    }
  }
}
```

### 2. エラー表示仕様

```python
# src/claude_integration/error_formatter.py
class ErrorFormatter:
    """エラー表示フォーマッター"""
    
    def format_error(self, error: BupSerenaError) -> str:
        """エラーメッセージフォーマット"""
        
        if isinstance(error, CommandParsingError):
            return self._format_command_error(error)
        elif isinstance(error, AnalysisError):
            return self._format_analysis_error(error)
        elif isinstance(error, MCPConnectionError):
            return self._format_mcp_error(error)
        else:
            return self._format_generic_error(error)
    
    def _format_command_error(self, error: CommandParsingError) -> str:
        """コマンド解析エラーフォーマット"""
        return f"""
❌ BupSerena Command Error
━━━━━━━━━━━━━━━━━━━━━━
Error: {error.message}
Command: {error.command}

💡 Suggestion: {error.suggestion}
📚 Help: [bupserena] help {error.attempted_command}
━━━━━━━━━━━━━━━━━━━━━━
"""
    
    def _format_analysis_error(self, error: AnalysisError) -> str:
        """解析エラーフォーマット"""
        return f"""
⚠️ BupSerena Analysis Error  
━━━━━━━━━━━━━━━━━━━━━━
File: {error.file_path}
Error: {error.message}

🛠️ Possible causes:
{self._format_error_causes(error.possible_causes)}

🔄 Try: [bupserena] analyze --fast {error.file_path}
━━━━━━━━━━━━━━━━━━━━━━
"""
```

## セッション管理

### 1. セッション状態管理

```python
# src/claude_integration/session_manager.py
class BupSerenaSessionManager:
    """セッション管理システム"""
    
    def __init__(self):
        self.current_session = None
        self.session_history = []
        self.session_storage_path = Path.home() / '.bupserena' / 'sessions'
        
    def start_session(self, project_path: Optional[Path] = None) -> str:
        """セッション開始"""
        
        session_id = f"bupserena_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        session = BupSerenaSession(
            id=session_id,
            project_path=project_path or Path.cwd(),
            started_at=datetime.now(),
            analysis_results={},
            command_history=[],
            context={}
        )
        
        self.current_session = session
        return session_id
    
    def save_session(self, name: Optional[str] = None) -> str:
        """セッション保存"""
        
        if not self.current_session:
            raise NoActiveSessionError("No active session to save")
        
        save_name = name or self.current_session.id
        save_path = self.session_storage_path / f"{save_name}.json"
        
        # セッションデータをJSONで保存
        session_data = {
            'id': self.current_session.id,
            'project_path': str(self.current_session.project_path),
            'started_at': self.current_session.started_at.isoformat(),
            'analysis_results': self._serialize_analysis_results(
                self.current_session.analysis_results
            ),
            'command_history': self.current_session.command_history,
            'context': self.current_session.context
        }
        
        save_path.parent.mkdir(parents=True, exist_ok=True)
        with open(save_path, 'w') as f:
            json.dump(session_data, f, indent=2)
        
        return save_name
```

### 2. 永続化とMCP連携

```python
# src/mcp_adapters/session_mcp_adapter.py
class SessionMCPAdapter:
    """セッション用MCP連携"""
    
    async def save_session_to_memory(self, session: BupSerenaSession):
        """セッションをMemory Integration MCPに保存"""
        
        session_context = {
            'type': 'bupserena_session',
            'session_id': session.id,
            'project_path': str(session.project_path),
            'analysis_summary': self._create_analysis_summary(session),
            'key_findings': self._extract_key_findings(session),
            'recommendations': self._extract_recommendations(session)
        }
        
        await self.memory_client.save_context(
            context_id=f"bupserena_session_{session.id}",
            context_data=session_context
        )
    
    async def load_session_from_memory(self, session_id: str) -> Optional[BupSerenaSession]:
        """Memory Integration MCPからセッション復元"""
        
        context_data = await self.memory_client.load_context(
            f"bupserena_session_{session_id}"
        )
        
        if context_data:
            return self._deserialize_session(context_data)
        
        return None
```

## Claude Codeフック統合

### 1. 自動解析フック

```python
# scripts/claude_hooks/bupserena_quality_hook.py
class BupSerenaQualityHook:
    """Claude Code品質チェックフック"""
    
    def __init__(self):
        self.analyzer = QuickAnalyzer()
        self.threshold_config = self._load_threshold_config()
    
    def on_file_saved(self, file_path: Path) -> Optional[str]:
        """ファイル保存時の自動品質チェック"""
        
        if not self._should_analyze_file(file_path):
            return None
        
        try:
            # 高速品質チェック
            result = self.analyzer.quick_quality_check(file_path)
            
            if result.has_critical_issues():
                return self._format_quality_warning(result)
            elif result.has_improvements():
                return self._format_quality_suggestions(result)
            
            return None
            
        except Exception as e:
            logger.error(f"Quality hook failed: {e}")
            return None
    
    def on_project_switch(self, project_path: Path) -> Optional[str]:
        """プロジェクト切り替え時の自動解析"""
        
        try:
            # プロジェクト品質サマリー生成
            summary = self.analyzer.generate_project_summary(project_path)
            
            return f"""
🔍 BupSerena Project Analysis
━━━━━━━━━━━━━━━━━━━━━━
📁 Project: {project_path.name}
📊 Quality Score: {summary.quality_score}/100
⚠️ Issues: {summary.issue_count} found

💡 Quick actions available:
  [bupserena] analyze . --fast
  [bupserena] quality . --report
━━━━━━━━━━━━━━━━━━━━━━
"""
        except Exception as e:
            logger.error(f"Project switch hook failed: {e}")
            return None
```

### 2. フック設定

```json
// .claude_hooks_config.json への統合
{
  "hooks": {
    "pre_execution": [
      {
        "name": "bupserena_quality_check",
        "script": "scripts/claude_hooks/bupserena_quality_hook.py",
        "enabled": true,
        "conditions": {
          "file_extensions": [".py"],
          "max_file_size": "10MB",
          "skip_patterns": ["__pycache__", ".git", "venv"]
        },
        "config": {
          "quick_mode": true,
          "auto_fix_enabled": false,
          "notification_level": "warning"
        }
      }
    ],
    "project_switch": [
      {
        "name": "bupserena_project_analysis",
        "script": "scripts/claude_hooks/bupserena_project_hook.py",
        "enabled": true,
        "conditions": {
          "has_python_files": true,
          "project_size_limit": "100MB"
        }
      }
    ]
  }
}
```

## 設定管理

### 1. 設定ファイル構造

```yaml
# config/bupserena.yml
bupserena:
  version: "1.0.0"
  
  # 解析設定
  analysis:
    default_depth: "standard"
    timeout_seconds: 300
    max_file_size: "10MB"
    parallel_jobs: 4
    cache_enabled: true
    cache_ttl: 3600
    
    # サポートファイル
    supported_languages:
      - python
      # - javascript  # Phase 2で追加予定
      # - typescript  # Phase 3で追加予定
    
    # 除外パターン
    exclude_patterns:
      - "__pycache__"
      - ".git"
      - ".venv"
      - "venv"
      - "node_modules"
      - "*.pyc"
  
  # 品質設定
  quality:
    complexity_threshold: 10
    maintainability_threshold: 70
    duplication_threshold: 0.1
    
    # アラートレベル
    alert_levels:
      low: 0.3
      medium: 0.6
      high: 0.8
      critical: 0.95
  
  # MCP設定  
  mcp:
    memory_integration:
      enabled: true
      timeout: 30
      retry_count: 3
      
    knowledge_graph:
      enabled: true
      batch_size: 50
      auto_create_entities: true
      
    sequential_thinking:
      enabled: false  # Phase 3で有効化
      model: "claude-3.5-sonnet"
      
    zen_consensus:
      enabled: false  # Phase 4で有効化
      models: ["claude-3.5-sonnet", "gpt-4"]
  
  # Claude Code統合設定
  claude_integration:
    interactive_mode: true
    auto_session_save: true
    result_format: "detailed"
    max_history: 100
    
    # コマンド設定
    command_prefix: "[bupserena]"
    enable_aliases: true
    show_suggestions: true
    
    # フック設定
    hooks:
      file_save_check: true
      project_switch_analysis: true
      auto_quality_alert: true
  
  # 出力設定
  output:
    default_format: "table"
    color_enabled: true
    unicode_enabled: true
    progress_bars: true
    
    # エクスポート設定
    export_formats: ["json", "csv", "html"]
    export_directory: "~/.bupserena/exports"
```

### 2. 動的設定管理

```python
# src/config/config_manager.py
class BupSerenaConfigManager:
    """設定管理システム"""
    
    def __init__(self):
        self.config_paths = [
            Path.cwd() / '.bupserena.yml',        # プロジェクト固有
            Path.home() / '.bupserena.yml',       # ユーザー固有
            Path(__file__).parent / 'default.yml' # デフォルト
        ]
        self.config = self._load_merged_config()
    
    def _load_merged_config(self) -> Dict[str, Any]:
        """設定ファイルの階層読み込み"""
        
        base_config = {}
        
        # 逆順で読み込み（優先度: プロジェクト > ユーザー > デフォルト）
        for config_path in reversed(self.config_paths):
            if config_path.exists():
                try:
                    with open(config_path) as f:
                        config_data = yaml.safe_load(f)
                        base_config = self._deep_merge(base_config, config_data)
                except Exception as e:
                    logger.warning(f"Config load failed: {config_path}: {e}")
        
        return base_config
    
    def get(self, key_path: str, default=None):
        """設定値取得（ドット記法対応）"""
        
        keys = key_path.split('.')
        value = self.config
        
        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key_path: str, value: Any, save_to_file: bool = True):
        """設定値設定"""
        
        keys = key_path.split('.')
        target = self.config
        
        # 親階層作成
        for key in keys[:-1]:
            if key not in target:
                target[key] = {}
            target = target[key]
        
        # 値設定
        target[keys[-1]] = value
        
        if save_to_file:
            self._save_user_config()
    
    def _save_user_config(self):
        """ユーザー設定保存"""
        user_config_path = Path.home() / '.bupserena.yml'
        user_config_path.parent.mkdir(exist_ok=True)
        
        with open(user_config_path, 'w') as f:
            yaml.dump(self.config, f, default_flow_style=False, indent=2)
```

## パフォーマンス最適化

### 1. 応答性確保

```python
# src/claude_integration/performance_optimizer.py
class PerformanceOptimizer:
    """パフォーマンス最適化"""
    
    def __init__(self):
        self.cache = LRUCache(maxsize=1000)
        self.background_executor = ThreadPoolExecutor(max_workers=2)
        
    async def optimize_command_response(self, command: ParsedCommand) -> CommandResult:
        """コマンド応答最適化"""
        
        # キャッシュチェック
        cache_key = self._generate_cache_key(command)
        cached_result = self.cache.get(cache_key)
        
        if cached_result and self._is_cache_valid(cached_result):
            return cached_result
        
        # プログレッシブレスポンス
        if command.is_long_running():
            return await self._execute_with_progress(command)
        else:
            return await self._execute_fast(command)
    
    async def _execute_with_progress(self, command: ParsedCommand) -> CommandResult:
        """プログレス表示付き実行"""
        
        progress = ProgressTracker(command.estimated_duration)
        
        # 即座に初期レスポンス返却
        initial_response = f"""
🔍 BupSerena Analysis Started
━━━━━━━━━━━━━━━━━━━━━━
📁 Target: {command.target_path}
⏱️ Estimated: ~{command.estimated_duration}s
🔄 Status: Initializing...

Results will be updated as analysis progresses.
━━━━━━━━━━━━━━━━━━━━━━
"""
        
        # バックグラウンド実行
        future = self.background_executor.submit(command.execute)
        
        return ProgressiveCommandResult(
            initial_response=initial_response,
            future=future,
            progress=progress
        )
```

### 2. キャッシュ戦略

```python
# src/core/caching_system.py
class AnalysisCacheSystem:
    """解析結果キャッシュシステム"""
    
    def __init__(self):
        self.file_cache = {}
        self.project_cache = {}
        self.dependency_cache = {}
        
    def get_file_analysis(self, file_path: Path) -> Optional[FileAnalysis]:
        """ファイル解析キャッシュ取得"""
        
        file_hash = self._calculate_file_hash(file_path)
        cache_key = f"{file_path}:{file_hash}"
        
        cached = self.file_cache.get(cache_key)
        if cached and self._is_cache_fresh(cached, max_age=3600):
            return cached.data
        
        return None
    
    def store_file_analysis(self, file_path: Path, analysis: FileAnalysis):
        """ファイル解析キャッシュ保存"""
        
        file_hash = self._calculate_file_hash(file_path)
        cache_key = f"{file_path}:{file_hash}"
        
        self.file_cache[cache_key] = CacheEntry(
            data=analysis,
            timestamp=datetime.now(),
            file_hash=file_hash
        )
        
        # キャッシュサイズ制限
        if len(self.file_cache) > 10000:
            self._evict_oldest_entries(self.file_cache)
```

## エラーハンドリング・復旧

### 1. グレースフル劣化

```python
# src/claude_integration/fallback_system.py
class FallbackSystem:
    """フォールバックシステム"""
    
    FALLBACK_STRATEGIES = [
        'full_analysis',      # 完全解析
        'cached_analysis',    # キャッシュ利用
        'partial_analysis',   # 部分解析
        'basic_analysis',     # 基本解析のみ
        'error_response'      # エラー応答
    ]
    
    async def execute_with_fallback(self, command: ParsedCommand) -> CommandResult:
        """フォールバック付きコマンド実行"""
        
        for strategy in self.FALLBACK_STRATEGIES:
            try:
                result = await self._execute_strategy(strategy, command)
                if result.is_successful():
                    if strategy != 'full_analysis':
                        result.add_warning(f"Fallback to {strategy} due to issues")
                    return result
                    
            except Exception as e:
                logger.warning(f"Strategy {strategy} failed: {e}")
                continue
        
        # 全戦略失敗
        return self._create_error_result(command, "All analysis strategies failed")
```

### 2. MCP接続失敗対応

```python
# src/mcp_adapters/connection_manager.py
class MCPConnectionManager:
    """MCP接続管理・復旧システム"""
    
    def __init__(self):
        self.connection_pool = {}
        self.circuit_breakers = {}
        self.fallback_cache = {}
    
    async def execute_with_resilience(self, mcp_name: str, operation: str, **kwargs):
        """復旧機能付きMCP実行"""
        
        circuit_breaker = self.circuit_breakers.get(mcp_name)
        
        # サーキットブレーカーチェック
        if circuit_breaker and circuit_breaker.is_open():
            return self._get_fallback_result(mcp_name, operation, **kwargs)
        
        try:
            # 通常実行
            result = await self._execute_mcp_operation(mcp_name, operation, **kwargs)
            
            # 成功時はブレーカーリセット
            if circuit_breaker:
                circuit_breaker.record_success()
            
            return result
            
        except MCPConnectionError as e:
            # 接続エラー時はブレーカー作動
            if not circuit_breaker:
                circuit_breaker = CircuitBreaker(failure_threshold=3, timeout=60)
                self.circuit_breakers[mcp_name] = circuit_breaker
            
            circuit_breaker.record_failure()
            
            # フォールバック実行
            return self._get_fallback_result(mcp_name, operation, **kwargs)
```

---

**最終更新**: 2025-01-15  
**統合設計**: Claude Code統合仕様完了  
**次ステップ**: Phase Design仕様書作成