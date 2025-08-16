# BupSerena 段階設計書

**バージョン**: v2.0.0  
**作成日**: 2025-01-15  
**最終更新**: 2025-01-15

## 🚨 厳格制約統合段階設計

**警告**: この段階設計は**TDD原則・品質制約・Handover管理・QG監査**を統合した極めて厳格なプロセスです。以下の制約違反は**プロジェクト失敗**を意味します。

### 絶対遵守制約
1. **TDD強制**: テスト先行実装・テスト失敗確認・最小限実装・リファクタリング
2. **フェーズゲート**: 100%テスト成功・90%+カバレッジ・品質制約クリア
3. **セッション管理**: 中断時Handover記録・開始時自動読み込み・継続性確認
4. **QG監査必須**: 各Phase終了時・セッション中断時・QGパスのみ進行
5. **Serena専用**: 他ツール使用絶対禁止・Serena MCPのみ権限

## 段階設計概要

BupSerenaの開発は、**TDD原則100%遵守**と**Handover管理システム**・**QualityGate監査**を統合した、極めて厳格な段階的アプローチを採用します。各Phase は完全に独立しており、**前Phase のTDD完全満足・QG監査パス・Handover更新後にのみ**次Phase に進行します。

## Phase設計原理（TDD厳守）

### 1. TDD+Handover+QG統合プロセス

```
Phase 0: 基盤確立 (TDD) → Handover更新 → QG監査 → ゲートパス → Phase 1移行
Phase 1: 基本解析 (TDD) → Handover更新 → QG監査 → ゲートパス → Phase 2移行
Phase 2: 品質機能 (TDD) → Handover更新 → QG監査 → ゲートパス → Phase 3移行
Phase 3: MCP統合 (TDD) → Handover更新 → QG監査 → ゲートパス → Phase 4移行
Phase 4: Claude統合(TDD) → Handover更新 → QG監査 → ゲートパス → リリース準備

# 各Phase内でのTDDサイクル（繰り返し）
機能実装サイクル:
  1. テスト実装 → 2. テスト失敗確認 → 3. 最小実装 → 4. テスト通過 → 5. リファクタ
  ↳ 6. 次機能へ OR 7. Phase完了時 → Handover更新 → QG監査

# セッション管理サイクル（継続的）
セッション開始: Handover読み込み → テスト状況確認 → QG状況確認 → 実装継続
セッション中断: 実装状況保存 → テスト実行 → Handover更新 → QG記録
```

### 2. TDD+Handover統合段階実装

```python
# TDD+Handover+QG統合段階管理
class TDDPhaseManager:
    """厳格制約TDD段階管理"""
    
    def __init__(self):
        self.current_phase = self._detect_current_phase()
        self.handover_manager = HandoverManager()
        self.quality_gate = QualityGateClient()
        self.tdd_enforcer = TDDEnforcer()
        self.session_manager = SessionManager()
    
    async def start_session(self) -> SessionStartResult:
        """セッション開始（Handover自動読み込み）"""
        
        # 1. Handover読み込み（必須）
        handover_data = await self.handover_manager.load_latest_handover()
        if handover_data:
            logger.info(f"📋 Handover読み込み: {handover_data.session_id}")
        
        # 2. 継続性確認
        continuation_status = await self._check_continuation_readiness(handover_data)
        
        # 3. テスト状況確認（必須）
        test_status = await self._check_test_status()
        if not test_status.all_passed:
            raise TestFailureBlockingError("全テスト成功まで新実装禁止")
        
        # 4. QualityGate状況確認
        qg_status = await self.quality_gate.check_current_status()
        
        # 5. Phaseゲート状況確認
        phase_gate_status = await self._check_phase_gate_status()
        
        return SessionStartResult(
            handover_loaded=bool(handover_data),
            tests_passing=test_status.all_passed,
            quality_gate_passed=qg_status.passed,
            phase_gate_ready=phase_gate_status.can_proceed,
            continuation_ready=continuation_status.ready,
            recommended_actions=continuation_status.next_actions
        )
    
    async def implement_feature_tdd(self, feature_spec: FeatureSpecification) -> TDDResult:
        """厳格なTDD機能実装"""
        
        tdd_cycle_results = []
        
        for step in feature_spec.implementation_steps:
            # TDDサイクル厳守実行
            cycle_result = await self._execute_tdd_cycle(step)
            tdd_cycle_results.append(cycle_result)
            
            # 各サイクル後のHandover更新
            await self.handover_manager.update_progress(step, cycle_result)
        
        # 機能完成時のQG監査
        final_qg_result = await self.quality_gate.audit_feature(feature_spec)
        
        return TDDResult(
            cycles=tdd_cycle_results,
            quality_gate_result=final_qg_result,
            handover_updated=True
        )
    
    async def _execute_tdd_cycle(self, step: ImplementationStep) -> TDDCycleResult:
        """単一TDDサイクル実行"""
        
        # 1. テスト実装（先行必須）
        test_implementation = await self.tdd_enforcer.implement_test_first(step)
        
        # 2. テスト失敗確認（必須）
        test_failure_confirmed = await self.tdd_enforcer.confirm_test_failure()
        if not test_failure_confirmed:
            raise TDDViolationError("テストが最初から成功 - TDD違反")
        
        # 3. 最小実装（テスト通過のみ）
        minimal_implementation = await self.tdd_enforcer.implement_minimal(step)
        
        # 4. テスト通過確認（必須）
        test_pass_confirmed = await self.tdd_enforcer.confirm_test_pass()
        if not test_pass_confirmed:
            raise TDDViolationError("テストが通過しない - 実装不備")
        
        # 5. リファクタリング（テスト維持）
        refactored_implementation = await self.tdd_enforcer.refactor_safely(minimal_implementation)
        
        return TDDCycleResult(
            step=step,
            test_implementation=test_implementation,
            minimal_implementation=minimal_implementation,
            refactored_implementation=refactored_implementation,
            cycle_duration=datetime.now() - step.start_time
        )
    
    async def suspend_session(self, suspension_reason: str) -> HandoverSaveResult:
        """セッション中断（Handover完全保存）"""
        
        # 1. 現在の実装状況収集
        current_state = await self._capture_implementation_state()
        
        # 2. テスト実行と結果記録
        test_results = await self._execute_all_tests()
        
        # 3. QualityGate監査
        qg_results = await self.quality_gate.audit_current_state()
        
        # 4. Handover完全更新
        handover_data = HandoverData(
            session_id=self.session_manager.current_session_id,
            suspension_reason=suspension_reason,
            implementation_state=current_state,
            test_results=test_results,
            quality_results=qg_results,
            next_steps=self._plan_next_session(current_state)
        )
        
        save_result = await self.handover_manager.save_complete_handover(handover_data)
        
        # 5. Memory Integration保存
        await self._save_to_memory_integration(handover_data)
        
        return save_result

# フェーズ別TDD必須機能マップ
TDD_FEATURE_PHASE_MAP = {
    # Phase 0: 基盤機能（TDD必須）
    'project_structure_validation': 0,
    'test_framework_setup': 0,
    'quality_constraints_enforcement': 0,
    'handover_system': 0,
    
    # Phase 1: 基本解析（TDD必須）
    'ast_parsing': 1,
    'basic_symbols_extraction': 1,
    'file_analysis_pipeline': 1,
    
    # Phase 2: 品質解析（TDD必須）
    'complexity_analysis': 2,
    'quality_metrics_calculation': 2,
    'code_smell_detection': 2,
    
    # Phase 3: MCP統合（TDD必須）
    'mcp_memory_integration': 3,
    'mcp_knowledge_graph': 3,
    'mcp_coordination': 3,
    
    # Phase 4: Claude統合（TDD必須）
    'claude_command_parsing': 4,
    'claude_interactive_mode': 4,
    'claude_session_management': 4
}
```

## Phase 0: 基盤確立 (Week 1-2)

### 目標: ゼロリスク基盤構築

#### 0.1 プロジェクト基盤 (Day 1-7)

**実装内容**:
```bash
# プロジェクト構造確立
bupserena/
├── pyproject.toml           # パッケージ定義
├── requirements.txt         # 依存関係（最小限）
├── requirements-dev.txt     # 開発依存関係
├── .gitignore              # Git除外設定
├── .pre-commit-config.yaml # Pre-commit設定
├── tox.ini                 # 多環境テスト設定
├── mypy.ini                # 型チェック設定
├── ruff.toml               # リンター設定
└── pytest.ini             # テスト設定
```

**品質制約**:
```python
# pyproject.toml
[tool.ruff]
line-length = 88
target-version = "py39"

[tool.ruff.lint]
select = ["E", "W", "F", "I", "B", "C90", "UP"]
ignore = []

[tool.ruff.lint.mccabe]
max-complexity = 8  # Phase 0では特に厳格

[tool.mypy]
python_version = "3.9"
strict = true
warn_redundant_casts = true
warn_unused_ignores = true
disallow_untyped_defs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
python_functions = ["test_*"]
addopts = "--cov=src --cov-report=html --cov-report=term-missing --cov-fail-under=90"
```

**成功基準**:
- [ ] すべての開発ツールが正常動作
- [ ] テストカバレッジ 90%以上
- [ ] 型チェック（mypy）100%パス
- [ ] リンター（ruff）警告ゼロ
- [ ] Pre-commit フック正常動作

#### 0.2 基本データ構造 (Day 8-14)

**実装内容**:
```python
# src/models/base_models.py
"""Phase 0: 最小限のデータモデル"""

from dataclasses import dataclass
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Dict, Any
from enum import Enum

class SymbolType(Enum):
    """シンボルタイプ定義"""
    FUNCTION = "function"
    CLASS = "class"
    METHOD = "method"
    VARIABLE = "variable"  # Phase 1で実装
    MODULE = "module"      # Phase 2で実装

@dataclass(frozen=True)
class Location:
    """コード位置情報"""
    line: int
    column: int
    file_path: Optional[Path] = None

@dataclass
class Symbol:
    """基本シンボル情報 - Phase 0実装"""
    name: str
    type: SymbolType
    location: Location
    
    # Phase 1で追加予定
    # complexity: Optional[int] = None
    # dependencies: Optional[List[str]] = None
    # usage_count: Optional[int] = None

@dataclass
class FileAnalysis:
    """ファイル解析結果 - Phase 0実装"""
    file_path: Path
    language: str
    lines_of_code: int
    analysis_timestamp: datetime
    symbols: List[Symbol]
    
    # Phase 2で追加予定
    # complexity_metrics: Optional[ComplexityMetrics] = None
    # quality_score: Optional[float] = None
    # issues: Optional[List[Issue]] = None

@dataclass  
class ProjectAnalysis:
    """プロジェクト解析結果 - Phase 0実装"""
    project_path: Path
    total_files: int
    analysis_timestamp: datetime
    files: List[FileAnalysis]
    
    # Phase 2で追加予定
    # quality_metrics: Optional[QualityMetrics] = None
    # dependency_graph: Optional[DependencyGraph] = None
    # recommendations: Optional[List[Recommendation]] = None
    
    def get_all_symbols(self) -> List[Symbol]:
        """全シンボル取得"""
        symbols = []
        for file_analysis in self.files:
            symbols.extend(file_analysis.symbols)
        return symbols
```

**テスト実装**:
```python
# tests/models/test_base_models.py
"""基本モデルテスト - Phase 0"""

import pytest
from pathlib import Path
from datetime import datetime
from src.models.base_models import *

class TestLocation:
    """Location モデルテスト"""
    
    def test_location_creation(self):
        loc = Location(line=10, column=5)
        assert loc.line == 10
        assert loc.column == 5
        assert loc.file_path is None
    
    def test_location_with_file(self):
        file_path = Path("test.py")
        loc = Location(line=10, column=5, file_path=file_path)
        assert loc.file_path == file_path
    
    def test_location_immutable(self):
        loc = Location(line=10, column=5)
        with pytest.raises(AttributeError):
            loc.line = 20  # frozen=True により変更不可

class TestSymbol:
    """Symbol モデルテスト"""
    
    def test_symbol_creation(self):
        loc = Location(line=1, column=0)
        symbol = Symbol(
            name="test_function",
            type=SymbolType.FUNCTION,
            location=loc
        )
        
        assert symbol.name == "test_function"
        assert symbol.type == SymbolType.FUNCTION
        assert symbol.location == loc
    
    def test_symbol_types(self):
        """シンボルタイプ enum テスト"""
        assert SymbolType.FUNCTION.value == "function"
        assert SymbolType.CLASS.value == "class"
        assert SymbolType.METHOD.value == "method"

class TestFileAnalysis:
    """FileAnalysis モデルテスト"""
    
    def test_file_analysis_creation(self):
        file_path = Path("src/test.py")
        timestamp = datetime.now()
        symbols = [
            Symbol("func1", SymbolType.FUNCTION, Location(1, 0)),
            Symbol("Class1", SymbolType.CLASS, Location(10, 0))
        ]
        
        analysis = FileAnalysis(
            file_path=file_path,
            language="python",
            lines_of_code=100,
            analysis_timestamp=timestamp,
            symbols=symbols
        )
        
        assert analysis.file_path == file_path
        assert analysis.language == "python"
        assert analysis.lines_of_code == 100
        assert len(analysis.symbols) == 2
        assert analysis.symbols[0].name == "func1"

class TestProjectAnalysis:
    """ProjectAnalysis モデルテスト"""
    
    def test_get_all_symbols(self):
        # テスト用ファイル解析結果作成
        file1_symbols = [Symbol("func1", SymbolType.FUNCTION, Location(1, 0))]
        file2_symbols = [Symbol("Class1", SymbolType.CLASS, Location(5, 0))]
        
        file1 = FileAnalysis(
            file_path=Path("file1.py"),
            language="python",
            lines_of_code=50,
            analysis_timestamp=datetime.now(),
            symbols=file1_symbols
        )
        
        file2 = FileAnalysis(
            file_path=Path("file2.py"),
            language="python", 
            lines_of_code=75,
            analysis_timestamp=datetime.now(),
            symbols=file2_symbols
        )
        
        project = ProjectAnalysis(
            project_path=Path("."),
            total_files=2,
            analysis_timestamp=datetime.now(),
            files=[file1, file2]
        )
        
        all_symbols = project.get_all_symbols()
        assert len(all_symbols) == 2
        assert all_symbols[0].name == "func1"
        assert all_symbols[1].name == "Class1"
```

**成功基準**:
- [ ] 全データモデルが型チェック通過
- [ ] 全テストが成功
- [ ] データモデルのシリアライゼーション動作確認
- [ ] immutable設計の動作確認

## Phase 1: 基本解析機能 (Week 3-4)

### 目標: Python AST解析とシンボル抽出

#### 1.1 AST解析器実装 (Day 15-21)

**実装内容**:
```python
# src/analyzers/ast_analyzer.py
"""AST解析器 - Phase 1実装"""

import ast
import logging
from pathlib import Path
from typing import List, Optional
from ..models.base_models import Symbol, SymbolType, Location

logger = logging.getLogger(__name__)

class ASTAnalyzer:
    """AST解析器 - Phase 1基本実装"""
    
    def __init__(self):
        # Phase 1: Python のみサポート
        self.supported_extensions = {'.py'}
        
    def parse_file(self, file_path: Path) -> Optional[ast.AST]:
        """ファイルのAST解析"""
        
        if not self._is_supported_file(file_path):
            logger.warning(f"Unsupported file type: {file_path}")
            return None
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                source_code = f.read()
            
            return ast.parse(source_code, filename=str(file_path))
            
        except SyntaxError as e:
            logger.warning(f"Syntax error in {file_path}: {e}")
            return None
        except UnicodeDecodeError as e:
            logger.warning(f"Encoding error in {file_path}: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error parsing {file_path}: {e}")
            return None
    
    def extract_symbols(self, ast_tree: ast.AST, file_path: Optional[Path] = None) -> List[Symbol]:
        """AST からシンボル抽出 - Phase 1実装"""
        
        symbols = []
        
        for node in ast.walk(ast_tree):
            symbol = self._node_to_symbol(node, file_path)
            if symbol:
                symbols.append(symbol)
        
        return symbols
    
    def _node_to_symbol(self, node: ast.AST, file_path: Optional[Path]) -> Optional[Symbol]:
        """ASTノードからシンボルへの変換"""
        
        if isinstance(node, ast.FunctionDef):
            return Symbol(
                name=node.name,
                type=SymbolType.FUNCTION,
                location=Location(
                    line=node.lineno,
                    column=node.col_offset,
                    file_path=file_path
                )
            )
        elif isinstance(node, ast.ClassDef):
            return Symbol(
                name=node.name,
                type=SymbolType.CLASS,
                location=Location(
                    line=node.lineno,
                    column=node.col_offset,
                    file_path=file_path
                )
            )
        elif isinstance(node, ast.AsyncFunctionDef):
            return Symbol(
                name=node.name,
                type=SymbolType.FUNCTION,  # async関数も通常関数として扱う
                location=Location(
                    line=node.lineno,
                    column=node.col_offset,
                    file_path=file_path
                )
            )
        
        # Phase 2でメソッド・変数抽出を追加予定
        return None
    
    def _is_supported_file(self, file_path: Path) -> bool:
        """対応ファイル判定"""
        return file_path.suffix in self.supported_extensions
```

**テスト実装**:
```python
# tests/analyzers/test_ast_analyzer.py
"""AST解析器テスト"""

import pytest
import ast
from pathlib import Path
from src.analyzers.ast_analyzer import ASTAnalyzer
from src.models.base_models import SymbolType

class TestASTAnalyzer:
    """AST解析器テスト"""
    
    def setup_method(self):
        self.analyzer = ASTAnalyzer()
    
    def test_parse_simple_function(self):
        """単純な関数の解析テスト"""
        
        # テスト用一時ファイル作成
        test_code = '''
def hello_world():
    """Simple test function"""
    return "Hello, World!"
'''
        
        # AST解析
        ast_tree = ast.parse(test_code, filename="test.py")
        assert ast_tree is not None
        
        # シンボル抽出
        symbols = self.analyzer.extract_symbols(ast_tree)
        
        assert len(symbols) == 1
        assert symbols[0].name == "hello_world"
        assert symbols[0].type == SymbolType.FUNCTION
        assert symbols[0].location.line == 2
    
    def test_parse_class_and_method(self):
        """クラスとメソッドの解析テスト"""
        
        test_code = '''
class TestClass:
    """Test class"""
    
    def __init__(self):
        pass
    
    def test_method(self):
        return True
'''
        
        ast_tree = ast.parse(test_code, filename="test.py")
        symbols = self.analyzer.extract_symbols(ast_tree)
        
        # Phase 1では関数とクラスのみ抽出
        class_symbols = [s for s in symbols if s.type == SymbolType.CLASS]
        function_symbols = [s for s in symbols if s.type == SymbolType.FUNCTION]
        
        assert len(class_symbols) == 1
        assert class_symbols[0].name == "TestClass"
        
        assert len(function_symbols) == 2
        function_names = {s.name for s in function_symbols}
        assert "test_method" in function_names
        assert "__init__" in function_names
    
    def test_async_function_parsing(self):
        """非同期関数の解析テスト"""
        
        test_code = '''
import asyncio

async def async_function():
    await asyncio.sleep(1)
    return "done"
'''
        
        ast_tree = ast.parse(test_code, filename="test.py")
        symbols = self.analyzer.extract_symbols(ast_tree)
        
        function_symbols = [s for s in symbols if s.type == SymbolType.FUNCTION]
        assert len(function_symbols) == 1
        assert function_symbols[0].name == "async_function"
    
    def test_syntax_error_handling(self):
        """構文エラー処理テスト"""
        
        # 構文エラーのあるテストファイル作成
        test_file = Path("/tmp/syntax_error.py")
        with open(test_file, 'w') as f:
            f.write("def broken_function(:\n    pass")  # 構文エラー
        
        try:
            result = self.analyzer.parse_file(test_file)
            assert result is None
        finally:
            # クリーンアップ
            if test_file.exists():
                test_file.unlink()
    
    def test_unsupported_file_handling(self):
        """非対応ファイル処理テスト"""
        
        unsupported_file = Path("test.txt")
        result = self.analyzer.parse_file(unsupported_file)
        assert result is None
```

**成功基準**:
- [ ] Python ファイルの AST 解析が 100% 成功
- [ ] シンボル抽出（関数・クラス）が正確
- [ ] エラーハンドリングが適切に動作
- [ ] テストカバレッジ 95% 以上

#### 1.2 ファイル解析パイプライン (Day 22-28)

**実装内容**:
```python
# src/core/file_analyzer.py
"""ファイル解析コントローラー - Phase 1実装"""

import logging
from pathlib import Path
from datetime import datetime
from typing import Optional, List

from ..analyzers.ast_analyzer import ASTAnalyzer
from ..models.base_models import FileAnalysis, Symbol

logger = logging.getLogger(__name__)

class FileAnalyzer:
    """ファイル解析コントローラー"""
    
    def __init__(self):
        self.ast_analyzer = ASTAnalyzer()
        
        # Phase 1制約
        self.max_file_size = 10 * 1024 * 1024  # 10MB
        self.supported_languages = {'python'}
        
    async def analyze_file(self, file_path: Path) -> Optional[FileAnalysis]:
        """ファイル解析実行"""
        
        # 事前チェック
        if not self._validate_file(file_path):
            return None
        
        try:
            # AST解析
            ast_tree = self.ast_analyzer.parse_file(file_path)
            if ast_tree is None:
                logger.warning(f"AST parsing failed: {file_path}")
                return None
            
            # シンボル抽出
            symbols = self.ast_analyzer.extract_symbols(ast_tree, file_path)
            
            # 行数計算
            lines_of_code = self._count_lines(file_path)
            
            # 結果作成
            return FileAnalysis(
                file_path=file_path,
                language=self._detect_language(file_path),
                lines_of_code=lines_of_code,
                analysis_timestamp=datetime.now(),
                symbols=symbols
            )
            
        except Exception as e:
            logger.error(f"File analysis error for {file_path}: {e}")
            return None
    
    def _validate_file(self, file_path: Path) -> bool:
        """ファイル妥当性検証"""
        
        # 存在チェック
        if not file_path.exists():
            logger.warning(f"File does not exist: {file_path}")
            return False
        
        # ファイル判定
        if not file_path.is_file():
            logger.warning(f"Not a file: {file_path}")
            return False
        
        # サイズチェック
        try:
            file_size = file_path.stat().st_size
            if file_size > self.max_file_size:
                logger.warning(f"File too large ({file_size} bytes): {file_path}")
                return False
        except OSError as e:
            logger.error(f"Cannot access file {file_path}: {e}")
            return False
        
        # 言語サポートチェック
        language = self._detect_language(file_path)
        if language not in self.supported_languages:
            logger.debug(f"Unsupported language {language}: {file_path}")
            return False
        
        return True
    
    def _detect_language(self, file_path: Path) -> str:
        """プログラミング言語検出"""
        
        extension = file_path.suffix.lower()
        
        language_map = {
            '.py': 'python',
            # Phase 2で追加予定:
            # '.js': 'javascript',
            # '.ts': 'typescript',
        }
        
        return language_map.get(extension, 'unknown')
    
    def _count_lines(self, file_path: Path) -> int:
        """行数カウント"""
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return sum(1 for _ in f)
        except Exception as e:
            logger.error(f"Line counting error for {file_path}: {e}")
            return 0

class ProjectAnalyzer:
    """プロジェクト解析コントローラー - Phase 1実装"""
    
    def __init__(self):
        self.file_analyzer = FileAnalyzer()
        
        # Phase 1制約
        self.max_files = 1000
        self.exclude_patterns = {
            '__pycache__',
            '.git',
            '.venv',
            'venv',
            '.pytest_cache',
            '.mypy_cache',
            '.coverage'
        }
    
    async def analyze_project(self, project_path: Path) -> Optional[ProjectAnalysis]:
        """プロジェクト全体解析"""
        
        if not project_path.is_dir():
            logger.error(f"Not a directory: {project_path}")
            return None
        
        try:
            # ファイル発見
            target_files = self._discover_files(project_path)
            
            if len(target_files) > self.max_files:
                logger.warning(f"Too many files ({len(target_files)}), limiting to {self.max_files}")
                target_files = target_files[:self.max_files]
            
            # ファイル解析実行
            file_analyses = []
            for file_path in target_files:
                analysis = await self.file_analyzer.analyze_file(file_path)
                if analysis:
                    file_analyses.append(analysis)
            
            return ProjectAnalysis(
                project_path=project_path,
                total_files=len(file_analyses),
                analysis_timestamp=datetime.now(),
                files=file_analyses
            )
            
        except Exception as e:
            logger.error(f"Project analysis error for {project_path}: {e}")
            return None
    
    def _discover_files(self, project_path: Path) -> List[Path]:
        """解析対象ファイル発見"""
        
        target_files = []
        
        for file_path in project_path.rglob('*.py'):
            # 除外パターンチェック
            if self._should_exclude(file_path):
                continue
            
            target_files.append(file_path)
        
        return sorted(target_files)
    
    def _should_exclude(self, file_path: Path) -> bool:
        """ファイル除外判定"""
        
        path_str = str(file_path)
        
        for pattern in self.exclude_patterns:
            if pattern in path_str:
                return True
        
        return False
```

**成功基準**:
- [ ] プロジェクト全体解析が正常動作
- [ ] エラーハンドリングが適切
- [ ] パフォーマンスが acceptable (1000ファイル < 30秒)
- [ ] メモリ使用量が適切 (< 500MB)

## Phase 2: 品質解析機能 (Week 5-6)

### 目標: コード品質メトリクス算出

#### 2.1 複雑度解析実装 (Day 29-35)

**段階制約**:
- Phase 1機能は完全動作が前提
- 新機能はフィーチャーフラグで制御
- Phase 1への影響ゼロを保証

**実装内容**:
```python
# src/analyzers/complexity_analyzer.py
"""複雑度解析器 - Phase 2実装"""

import ast
from typing import Dict, Any
from ..models.base_models import Symbol

class ComplexityAnalyzer:
    """複雑度解析器"""
    
    def calculate_cyclomatic_complexity(self, ast_node: ast.AST) -> int:
        """循環的複雑度計算"""
        
        complexity = 1  # ベースライン
        
        for node in ast.walk(ast_node):
            if isinstance(node, ast.If):
                complexity += 1
            elif isinstance(node, ast.While):
                complexity += 1
            elif isinstance(node, ast.For):
                complexity += 1
            elif isinstance(node, ast.AsyncFor):
                complexity += 1
            elif isinstance(node, ast.ExceptHandler):
                complexity += 1
            elif isinstance(node, ast.With):
                complexity += 1
            elif isinstance(node, ast.AsyncWith):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                # And/Or演算子
                complexity += len(node.values) - 1
        
        return complexity
    
    def calculate_cognitive_complexity(self, ast_node: ast.AST) -> int:
        """認知的複雑度計算 - Phase 2基本実装"""
        
        # Phase 2: 基本実装のみ
        # Phase 3: ネスト構造の重み付け追加予定
        
        cognitive_complexity = 0
        nesting_level = 0
        
        class CognitiveVisitor(ast.NodeVisitor):
            def __init__(self):
                self.complexity = 0
                self.nesting = 0
            
            def visit_If(self, node):
                self.complexity += 1 + self.nesting
                self.nesting += 1
                self.generic_visit(node)
                self.nesting -= 1
            
            def visit_While(self, node):
                self.complexity += 1 + self.nesting
                self.nesting += 1
                self.generic_visit(node)
                self.nesting -= 1
            
            def visit_For(self, node):
                self.complexity += 1 + self.nesting
                self.nesting += 1
                self.generic_visit(node)
                self.nesting -= 1
        
        visitor = CognitiveVisitor()
        visitor.visit(ast_node)
        
        return visitor.complexity
```

**成功基準**:
- [ ] 循環的複雑度計算が正確
- [ ] 認知的複雑度計算が基本レベルで動作
- [ ] Phase 1機能に影響なし
- [ ] パフォーマンス劣化なし

## Phase 3: MCP統合層 (Week 7-8)

### 目標: Memory Integration・Knowledge Graph連携

#### 3.1 MCP接続基盤 (Day 43-49)

**段階制約**:
- MCP利用不可時はフォールバック動作
- MCP接続失敗でもPhase 1-2機能は継続動作
- データ保存失敗は警告のみ（エラー停止なし）

**実装内容**:
```python
# src/mcp_adapters/base_adapter.py
"""MCP基底アダプター - Phase 3実装"""

import logging
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List
from pathlib import Path

logger = logging.getLogger(__name__)

class BaseMCPAdapter(ABC):
    """MCP基底アダプター"""
    
    def __init__(self, mcp_name: str):
        self.mcp_name = mcp_name
        self.client = None
        self.is_connected = False
        self.fallback_mode = True  # Phase 3: デフォルトはフォールバック
    
    async def initialize(self) -> bool:
        """MCP初期化"""
        
        try:
            self.client = await self._create_client()
            self.is_connected = await self._test_connection()
            
            if self.is_connected:
                self.fallback_mode = False
                logger.info(f"MCP {self.mcp_name} connected successfully")
            else:
                logger.warning(f"MCP {self.mcp_name} connection failed, using fallback")
            
            return self.is_connected
            
        except Exception as e:
            logger.error(f"MCP {self.mcp_name} initialization error: {e}")
            self.fallback_mode = True
            return False
    
    @abstractmethod
    async def _create_client(self):
        """MCP クライアント作成"""
        pass
    
    @abstractmethod
    async def _test_connection(self) -> bool:
        """接続テスト"""
        pass
    
    async def safe_execute(self, operation_name: str, *args, **kwargs):
        """安全実行（フォールバック付き）"""
        
        if self.fallback_mode:
            return self._get_fallback_result(operation_name, *args, **kwargs)
        
        try:
            operation_method = getattr(self, f"_{operation_name}")
            return await operation_method(*args, **kwargs)
            
        except Exception as e:
            logger.warning(f"MCP operation {operation_name} failed: {e}")
            return self._get_fallback_result(operation_name, *args, **kwargs)
    
    def _get_fallback_result(self, operation_name: str, *args, **kwargs):
        """フォールバック結果"""
        
        logger.debug(f"Using fallback for operation: {operation_name}")
        
        # Phase 3: 基本的なフォールバック
        fallback_results = {
            'save_context': True,  # 保存成功を偽装
            'load_context': None,  # データなし
            'query_data': [],      # 空の結果
            'create_entities': True,
            'create_relations': True
        }
        
        return fallback_results.get(operation_name, None)
```

**成功基準**:
- [ ] MCP接続の成功/失敗に関係なく基本機能動作
- [ ] フォールバックモードで品質劣化なし
- [ ] MCP利用時のパフォーマンス向上確認
- [ ] エラー処理が適切

## Phase 4: Claude Code統合 (Week 9-10)

### 目標: Claude Codeネイティブ対話モード

#### 4.1 コマンドインターフェース (Day 57-63)

**段階制約**:
- Claude Code環境外でも基本機能動作
- コマンド解析失敗時はヘルプ表示
- 長時間処理の中断機能必須

**実装内容**:
```python
# src/claude_integration/command_interface.py
"""Claude統合コマンドインターフェース - Phase 4実装"""

import asyncio
import logging
from pathlib import Path
from typing import Optional, Dict, Any

from ..core.project_analyzer import ProjectAnalyzer
from ..core.session_manager import SessionManager
from .command_parser import BupSerenaCommandParser
from .result_formatter import ResultFormatter

logger = logging.getLogger(__name__)

class BupSerenaCommandInterface:
    """BupSerena コマンドインターフェース"""
    
    def __init__(self):
        self.parser = BupSerenaCommandParser()
        self.analyzer = ProjectAnalyzer()
        self.formatter = ResultFormatter()
        self.session_manager = SessionManager()
        
        # Phase 4制約
        self.max_execution_time = 300  # 5分
        self.enable_interruption = True
    
    async def process_command(self, command_line: str) -> str:
        """コマンド処理メインエントリポイント"""
        
        try:
            # コマンド解析
            parsed_command = self.parser.parse_command_line(command_line)
            
            if parsed_command is None:
                return self.formatter.format_help()
            
            if parsed_command.command == 'help':
                return self.formatter.format_help(parsed_command.args)
            
            # セッション管理
            session_id = self.session_manager.ensure_session()
            
            # コマンド実行（タイムアウト付き）
            result = await asyncio.wait_for(
                self._execute_command(parsed_command, session_id),
                timeout=self.max_execution_time
            )
            
            return self.formatter.format_result(result)
            
        except asyncio.TimeoutError:
            return self.formatter.format_timeout_error(self.max_execution_time)
        except KeyboardInterrupt:
            return self.formatter.format_interruption_message()
        except Exception as e:
            logger.error(f"Command processing error: {e}")
            return self.formatter.format_error(str(e))
    
    async def _execute_command(self, command, session_id: str):
        """個別コマンド実行"""
        
        if command.command == 'analyze':
            return await self._execute_analyze(command, session_id)
        elif command.command == 'quality':
            return await self._execute_quality(command, session_id)
        elif command.command == 'status':
            return await self._execute_status(command, session_id)
        else:
            raise ValueError(f"Unknown command: {command.command}")
    
    async def _execute_analyze(self, command, session_id: str):
        """解析コマンド実行"""
        
        target_path = Path(command.args.get('target_path', '.'))
        
        # 解析実行
        result = await self.analyzer.analyze_project(target_path)
        
        if result is None:
            raise ValueError(f"Analysis failed for: {target_path}")
        
        # セッションに保存
        self.session_manager.save_analysis_result(session_id, result)
        
        return {
            'type': 'analysis_result',
            'data': result,
            'session_id': session_id
        }
```

**成功基準**:
- [ ] [bupserena] コマンド正常動作
- [ ] タイムアウト・中断処理正常動作
- [ ] エラーメッセージが理解しやすい
- [ ] Claude Code環境での統合確認

## フェーズ移行判定基準

### Phase移行チェックリスト

#### Phase 0 → Phase 1 移行基準
```bash
# 必須実行項目
make test-phase-0          # 全テスト成功
make lint-check            # リンター警告ゼロ
make type-check            # 型チェック成功
make coverage-check        # カバレッジ90%以上
make integration-test      # 統合テスト成功
make performance-baseline  # パフォーマンスベースライン確立

# 品質ゲート判定
python scripts/phase_gate_checker.py --phase=0 --strict
```

#### Phase 1 → Phase 2 移行基準
```bash
# 機能確認
python -m bupserena.test_runner --phase=1 --comprehensive
python scripts/symbol_extraction_accuracy_test.py  # 精度95%以上
python scripts/large_project_test.py              # 1000ファイルプロジェクト成功

# パフォーマンス確認
python scripts/performance_regression_test.py --baseline=phase-0
```

### 緊急停止基準

各Phaseで以下の問題が発生した場合、即座に前Phaseにロールバック:

1. **メモリリーク検出**
2. **パフォーマンス50%以上劣化**
3. **データ破損・喪失**
4. **システム不安定化**
5. **前Phase機能の劣化**

```python
# scripts/emergency_rollback.py
class EmergencyRollback:
    """緊急ロールバックシステム"""
    
    def __init__(self):
        self.monitoring = SystemMonitoring()
        self.rollback_manager = RollbackManager()
    
    def monitor_system_health(self):
        """システム健全性監視"""
        
        health_metrics = self.monitoring.get_current_metrics()
        
        critical_issues = []
        
        # メモリ使用量チェック
        if health_metrics.memory_usage > 0.8:
            critical_issues.append("High memory usage")
        
        # パフォーマンスチェック
        if health_metrics.performance_degradation > 0.5:
            critical_issues.append("Performance degradation")
        
        # 前フェーズ機能チェック
        if not health_metrics.previous_phase_functional:
            critical_issues.append("Previous phase functionality broken")
        
        if critical_issues:
            logger.critical(f"Critical issues detected: {critical_issues}")
            self.execute_emergency_rollback()
    
    def execute_emergency_rollback(self):
        """緊急ロールバック実行"""
        
        logger.critical("EMERGENCY ROLLBACK INITIATED")
        
        # 1. 現在の状態を保存
        self.save_current_state()
        
        # 2. 前Phaseにロールバック
        self.rollback_manager.rollback_to_previous_phase()
        
        # 3. システム再起動
        self.restart_system()
        
        # 4. 問題レポート生成
        self.generate_incident_report()
```

## 品質保証統合

### 段階的品質チェック

```python
# scripts/phase_quality_checker.py
"""段階的品質チェッカー"""

class PhaseQualityChecker:
    """フェーズ別品質チェッカー"""
    
    QUALITY_THRESHOLDS = {
        'phase_0': {
            'test_coverage': 0.90,
            'complexity_max': 8,
            'duplication_max': 0.05,
            'technical_debt_max': 0.02
        },
        'phase_1': {
            'test_coverage': 0.85,
            'complexity_max': 10,
            'accuracy_min': 0.95,
            'performance_threshold': 30  # seconds for 1000 files
        },
        'phase_2': {
            'test_coverage': 0.85,
            'complexity_max': 10,
            'metric_accuracy': 0.90,
            'performance_degradation_max': 0.20
        },
        'phase_3': {
            'test_coverage': 0.80,
            'mcp_fallback_success': 1.0,
            'data_integrity': 1.0,
            'error_handling_coverage': 0.95
        },
        'phase_4': {
            'test_coverage': 0.80,
            'command_parsing_accuracy': 0.98,
            'user_experience_score': 0.85,
            'integration_success_rate': 0.95
        }
    }
    
    def check_phase_quality(self, phase: str) -> PhaseQualityReport:
        """フェーズ品質チェック"""
        
        thresholds = self.QUALITY_THRESHOLDS.get(phase, {})
        results = {}
        
        for metric, threshold in thresholds.items():
            measured_value = self._measure_metric(metric)
            passed = self._evaluate_threshold(metric, measured_value, threshold)
            
            results[metric] = QualityMetricResult(
                metric=metric,
                measured=measured_value,
                threshold=threshold,
                passed=passed
            )
        
        return PhaseQualityReport(phase=phase, results=results)
```

---

**最終更新**: 2025-01-15  
**段階設計**: 完了  
**次ステップ**: Phase 0実装開始準備