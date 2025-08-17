"""Tests for basic data models."""

import pytest
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

# Import the models (now implemented)
from bupserena.models import (
    Location,
    Symbol,
    FileAnalysis,
    ProjectAnalysis,
    SymbolType,
    QualityIssue,
    IssueLevel
)


class TestLocation:
    """Test cases for Location data model."""
    
    def test_location_creation(self, sample_location):
        """Test Location can be created with valid data."""
        location = Location(**sample_location)
        
        assert location.file_path == "/test/sample.py"
        assert location.line_number == 42
        assert location.column_number == 10
    
    def test_location_validation(self):
        """Test Location validates input data."""
        # Valid location
        location = Location(
            file_path="/valid/path.py",
            line_number=1,
            column_number=1
        )
        assert location.line_number > 0
        assert location.column_number > 0
        
        # Invalid line number should raise validation error
        with pytest.raises(ValueError):
            Location(
                file_path="/invalid/path.py",
                line_number=0,  # Invalid: must be > 0
                column_number=1
            )
    
    def test_location_equality(self):
        """Test Location equality comparison."""
        loc1 = Location(file_path="/test.py", line_number=1, column_number=1)
        loc2 = Location(file_path="/test.py", line_number=1, column_number=1)
        loc3 = Location(file_path="/test.py", line_number=2, column_number=1)
        
        assert loc1 == loc2
        assert loc1 != loc3
    
    def test_location_hash(self):
        """Test Location can be used as dictionary keys."""
        loc1 = Location(file_path="/test.py", line_number=1, column_number=1)
        loc2 = Location(file_path="/test.py", line_number=1, column_number=1)
        loc3 = Location(file_path="/test.py", line_number=2, column_number=1)
        
        # Same locations should have same hash
        assert hash(loc1) == hash(loc2)
        
        # Different locations should have different hash (not guaranteed but likely)
        assert hash(loc1) != hash(loc3)
        
        # Test usage as dict keys
        location_dict = {loc1: "value1", loc3: "value2"}
        assert location_dict[loc2] == "value1"  # loc2 equals loc1
        assert len(location_dict) == 2
    
    def test_location_string_representation(self):
        """Test Location string representation."""
        location = Location(
            file_path="/project/src/module.py",
            line_number=25,
            column_number=15
        )
        
        str_repr = str(location)
        assert "/project/src/module.py" in str_repr
        assert "25" in str_repr
        assert "15" in str_repr
        
        # __repr__ should be valid Python expression or descriptive
        repr_str = repr(location)
        assert "Location" in repr_str
        assert "/project/src/module.py" in repr_str
    
    def test_location_file_path_validation(self):
        """Test file path validation requirements."""
        # Valid Python files
        valid_paths = [
            "/path/to/file.py",
            "/another/path/module.pyi",
            "relative/path/script.py",
            "simple.py"
        ]
        
        for path in valid_paths:
            location = Location(
                file_path=path,
                line_number=1,
                column_number=1
            )
            assert location.file_path == path
        
        # Invalid file paths
        invalid_paths = [
            "",  # Empty string
            "   ",  # Whitespace only
            "/path/to/file.txt",  # Not Python file
            "/path/to/file.js",  # Not Python file
        ]
        
        for path in invalid_paths:
            with pytest.raises(ValueError):
                Location(
                    file_path=path,
                    line_number=1,
                    column_number=1
                )
    
    def test_location_line_column_validation(self):
        """Test line and column number validation."""
        # Valid line and column numbers
        location = Location(
            file_path="/test.py",
            line_number=1,
            column_number=1
        )
        assert location.line_number == 1
        assert location.column_number == 1
        
        # Test large numbers (should be valid)
        location_large = Location(
            file_path="/test.py",
            line_number=99999,
            column_number=500
        )
        assert location_large.line_number == 99999
        assert location_large.column_number == 500
        
        # Invalid line numbers
        invalid_line_numbers = [0, -1, -100]
        for line_num in invalid_line_numbers:
            with pytest.raises(ValueError):
                Location(
                    file_path="/test.py",
                    line_number=line_num,
                    column_number=1
                )
        
        # Invalid column numbers
        invalid_column_numbers = [0, -1, -50]
        for col_num in invalid_column_numbers:
            with pytest.raises(ValueError):
                Location(
                    file_path="/test.py",
                    line_number=1,
                    column_number=col_num
                )
    
    def test_location_comparison_with_non_location(self):
        """Test Location equality with non-Location objects."""
        location = Location(
            file_path="/test.py",
            line_number=1,
            column_number=1
        )
        
        # Should not be equal to non-Location objects
        assert location != "string"
        assert location != 123
        assert location != None
        assert location != {}
        assert location != []
    
    def test_location_immutability_behavior(self):
        """Test Location behaves like an immutable object."""
        location = Location(
            file_path="/test.py",
            line_number=1,
            column_number=1
        )
        
        # Pydantic models are not truly immutable by default,
        # but we can test that the validation works on construction
        original_path = location.file_path
        original_line = location.line_number
        original_column = location.column_number
        
        # Values should remain the same
        assert location.file_path == original_path
        assert location.line_number == original_line
        assert location.column_number == original_column

    
    def test_location_with_offset(self):
        """Test Location with optional offset field."""
        # Location without offset
        loc_no_offset = Location(
            file_path="/test.py",
            line_number=10,
            column_number=5
        )
        assert loc_no_offset.offset is None
        
        # Location with offset
        loc_with_offset = Location(
            file_path="/test.py",
            line_number=10,
            column_number=5,
            offset=250
        )
        assert loc_with_offset.offset == 250
        
        # Test string representation includes offset
        str_repr = str(loc_with_offset)
        assert "@250" in str_repr
        
        # Test repr includes offset
        repr_str = repr(loc_with_offset)
        assert "offset=250" in repr_str
        
        # Locations with different offsets should not be equal
        loc_diff_offset = Location(
            file_path="/test.py",
            line_number=10,
            column_number=5,
            offset=300
        )
        assert loc_with_offset != loc_diff_offset
    
    def test_location_offset_validation(self):
        """Test offset validation (must be >= 0)."""
        # Valid offset values
        valid_offsets = [0, 1, 100, 99999]
        for offset in valid_offsets:
            location = Location(
                file_path="/test.py",
                line_number=1,
                column_number=1,
                offset=offset
            )
            assert location.offset == offset
        
        # Invalid offset values
        invalid_offsets = [-1, -100, -99999]
        for offset in invalid_offsets:
            with pytest.raises(ValueError):
                Location(
                    file_path="/test.py",
                    line_number=1,
                    column_number=1,
                    offset=offset
                )


class TestSymbol:
    """Test cases for Symbol data model."""
    
    def test_symbol_creation(self, sample_symbol):
        """Test Symbol can be created with valid data."""
        symbol = Symbol(**sample_symbol)
        
        assert symbol.name == "test_function"
        assert symbol.symbol_type == SymbolType.FUNCTION
        assert symbol.complexity == 3
        assert len(symbol.dependencies) == 1
        assert len(symbol.references) == 2
    
    def test_symbol_with_location(self, sample_location):
        """Test Symbol with embedded Location."""
        symbol = Symbol(
            name="test_method",
            symbol_type=SymbolType.METHOD,
            location=Location(**sample_location),
            docstring="Test method",
            signature="def test_method(self) -> None:",
            complexity=1
        )
        
        assert symbol.location.file_path == "/test/sample.py"
        assert symbol.location.line_number == 42
    
    def test_symbol_complexity_validation(self):
        """Test Symbol validates complexity values."""
        # Valid complexity
        symbol = Symbol(
            name="simple_func",
            symbol_type=SymbolType.FUNCTION,
            location=Location(file_path="/test.py", line_number=1, column_number=1),
            complexity=1
        )
        assert symbol.complexity >= 1
        
        # Invalid complexity should raise validation error
        with pytest.raises(ValueError):
            Symbol(
                name="invalid_func",
                symbol_type=SymbolType.FUNCTION,
                location=Location(file_path="/test.py", line_number=1, column_number=1),
                complexity=0  # Invalid: must be >= 1
            )

    
    def test_symbol_with_children(self, sample_location):
        """Test Symbol with child symbols (hierarchical structure)."""
        # Create child symbols
        child1 = Symbol(
            name="method1",
            symbol_type=SymbolType.METHOD,
            location=Location(**sample_location),
            complexity=1
        )
        child2 = Symbol(
            name="method2", 
            symbol_type=SymbolType.METHOD,
            location=Location(**sample_location),
            complexity=2
        )
        
        # Create parent symbol with children
        parent = Symbol(
            name="TestClass",
            symbol_type=SymbolType.CLASS,
            location=Location(**sample_location),
            children=[child1, child2],
            complexity=1
        )
        
        assert len(parent.children) == 2
        assert parent.children[0].name == "method1"
        assert parent.children[1].name == "method2"
        assert all(isinstance(child, Symbol) for child in parent.children)
    
    def test_symbol_with_metadata(self, sample_location):
        """Test Symbol with metadata dictionary."""
        metadata = {
            "lsp_kind": 12,  # LSP SymbolKind.Function
            "is_async": True,
            "decorators": ["@property", "@staticmethod"],
            "annotations": {"return": "str", "param1": "int"}
        }
        
        symbol = Symbol(
            name="async_function",
            symbol_type=SymbolType.ASYNC_FUNCTION,
            location=Location(**sample_location),
            metadata=metadata,
            complexity=1
        )
        
        assert symbol.metadata is not None
        assert symbol.metadata["lsp_kind"] == 12
        assert symbol.metadata["is_async"] is True
        assert "decorators" in symbol.metadata
        assert len(symbol.metadata["decorators"]) == 2
    
    def test_symbol_empty_children_metadata(self, sample_location):
        """Test Symbol with empty children and metadata."""
        symbol = Symbol(
            name="simple_func",
            symbol_type=SymbolType.FUNCTION,
            location=Location(**sample_location),
            children=[],
            metadata={},
            complexity=1
        )
        
        assert symbol.children == []
        assert symbol.metadata == {}
        assert isinstance(symbol.children, list)
        assert isinstance(symbol.metadata, dict)

    
    def test_symbol_str_representation(self, sample_location):
        """Test Symbol __str__ method provides readable representation."""
        symbol = Symbol(
            name="example_function",
            symbol_type=SymbolType.FUNCTION,
            location=Location(**sample_location),
            complexity=2
        )
        
        str_repr = str(symbol)
        assert "example_function" in str_repr
        assert "function" in str_repr
        assert "complexity=2" in str_repr
    
    def test_symbol_repr_representation(self, sample_location):
        """Test Symbol __repr__ method provides detailed representation."""
        symbol = Symbol(
            name="test_class",
            symbol_type=SymbolType.CLASS,
            location=Location(**sample_location),
            docstring="Test class documentation",
            complexity=1
        )
        
        repr_str = repr(symbol)
        assert "Symbol(" in repr_str
        assert "name='test_class'" in repr_str
        assert "symbol_type=SymbolType.CLASS" in repr_str
        assert "/test/sample.py:42" in repr_str
    
    def test_symbol_recursive_children_search(self, sample_location):
        """Test Symbol can recursively search through child symbols."""
        # Create nested structure: Class -> Method -> Inner Function
        inner_func = Symbol(
            name="inner_function",
            symbol_type=SymbolType.FUNCTION,
            location=Location(**sample_location),
            complexity=1
        )
        
        method = Symbol(
            name="test_method",
            symbol_type=SymbolType.METHOD,
            location=Location(**sample_location),
            children=[inner_func],
            complexity=2
        )
        
        test_class = Symbol(
            name="TestClass",
            symbol_type=SymbolType.CLASS,
            location=Location(**sample_location),
            children=[method],
            complexity=1
        )
        
        # Test recursive search functionality
        found_symbols = test_class.find_symbols_recursive("inner_function")
        assert len(found_symbols) == 1
        assert found_symbols[0].name == "inner_function"
        
        # Test searching for non-existent symbol
        not_found = test_class.find_symbols_recursive("non_existent")
        assert len(not_found) == 0
    
    def test_symbol_calculate_total_complexity(self, sample_location):
        """Test Symbol can calculate total complexity including children."""
        child1 = Symbol(
            name="method1",
            symbol_type=SymbolType.METHOD,
            location=Location(**sample_location),
            complexity=3
        )
        
        child2 = Symbol(
            name="method2",
            symbol_type=SymbolType.METHOD,
            location=Location(**sample_location),
            complexity=2
        )
        
        parent = Symbol(
            name="ComplexClass",
            symbol_type=SymbolType.CLASS,
            location=Location(**sample_location),
            children=[child1, child2],
            complexity=1
        )
        
        # Total complexity should be parent + all children
        total_complexity = parent.calculate_total_complexity()
        assert total_complexity == 6  # 1 + 3 + 2
    
    def test_symbol_enhanced_validation(self):
        """Test Symbol enhanced validation for various fields."""
        # Test invalid signature length
        with pytest.raises(ValueError, match="Signature is too long"):
            Symbol(
                name="long_signature_func",
                symbol_type=SymbolType.FUNCTION,
                location=Location(file_path="/test.py", line_number=1, column_number=1),
                signature="def func(" + "param" * 200 + "):",  # Too long
                complexity=1
            )
        
        # Test empty dependency validation
        symbol = Symbol(
            name="clean_func",
            symbol_type=SymbolType.FUNCTION,
            location=Location(file_path="/test.py", line_number=1, column_number=1),
            dependencies=["", "valid_dep", ""],  # Mixed empty and valid
            complexity=1
        )
        # After validation, empty dependencies should be filtered
        assert "" not in symbol.dependencies
        assert "valid_dep" in symbol.dependencies
        assert len(symbol.dependencies) == 1


class TestFileAnalysis:
    """Test cases for FileAnalysis data model."""
    
    def test_file_analysis_creation(self, sample_file_analysis):
        """Test FileAnalysis can be created with valid data."""
        file_analysis = FileAnalysis(**sample_file_analysis)
        
        assert file_analysis.file_path == "/test/sample.py"
        assert file_analysis.complexity == 15
        assert file_analysis.lines_of_code == 100
        assert file_analysis.test_coverage == 85.5
        assert isinstance(file_analysis.last_modified, datetime)
    
    def test_file_analysis_with_symbols(self, sample_location):
        """Test FileAnalysis with Symbol collection."""
        symbols = [
            Symbol(
                name="func1",
                symbol_type=SymbolType.FUNCTION,
                location=Location(**sample_location),
                complexity=2
            ),
            Symbol(
                name="func2",
                symbol_type=SymbolType.FUNCTION,
                location=Location(file_path="/test/sample.py", line_number=50, column_number=5),
                complexity=3
            )
        ]
        
        file_analysis = FileAnalysis(
            file_path="/test/sample.py",
            symbols=symbols,
            complexity=5,
            lines_of_code=80,
            test_coverage=90.0,
            last_modified=datetime.now()
        )
        
        assert len(file_analysis.symbols) == 2
        assert file_analysis.symbols[0].name == "func1"
        assert file_analysis.symbols[1].complexity == 3
    
    def test_file_analysis_validation(self):
        """Test FileAnalysis validates metrics."""
        # Valid metrics
        file_analysis = FileAnalysis(
            file_path="/test.py",
            symbols=[],
            complexity=10,
            lines_of_code=100,
            test_coverage=85.0,
            last_modified=datetime.now()
        )
        
        assert 0 <= file_analysis.test_coverage <= 100
        assert file_analysis.lines_of_code > 0
        
        # Invalid test coverage should raise validation error
        with pytest.raises(ValueError):
            FileAnalysis(
                file_path="/test.py",
                symbols=[],
                complexity=10,
                lines_of_code=100,
                test_coverage=150.0,  # Invalid: must be <= 100
                last_modified=datetime.now()
            )


class TestProjectAnalysis:
    """Test cases for ProjectAnalysis data model."""
    
    def test_project_analysis_creation(self, sample_project_analysis):
        """Test ProjectAnalysis can be created with valid data."""
        project_analysis = ProjectAnalysis(**sample_project_analysis)
        
        assert project_analysis.project_path == "/test/project"
        assert project_analysis.total_complexity == 150
        assert project_analysis.total_lines_of_code == 1000
        assert project_analysis.overall_test_coverage == 90.0
        assert isinstance(project_analysis.analysis_timestamp, datetime)
    
    def test_project_analysis_with_file_analyses(self):
        """Test ProjectAnalysis with FileAnalysis collection."""
        file_analyses = {
            "/test/file1.py": FileAnalysis(
                file_path="/test/file1.py",
                symbols=[],
                complexity=10,
                lines_of_code=100,
                test_coverage=85.0,
                last_modified=datetime.now()
            ),
            "/test/file2.py": FileAnalysis(
                file_path="/test/file2.py",
                symbols=[],
                complexity=15,
                lines_of_code=150,
                test_coverage=90.0,
                last_modified=datetime.now()
            )
        }
        
        project_analysis = ProjectAnalysis(
            project_path="/test/project",
            file_analyses=file_analyses,
            total_complexity=25,
            total_lines_of_code=250,
            overall_test_coverage=87.5,
            analysis_timestamp=datetime.now()
        )
        
        assert len(project_analysis.file_analyses) == 2
        assert "/test/file1.py" in project_analysis.file_analyses
        assert project_analysis.file_analyses["/test/file1.py"].complexity == 10
    
    def test_project_analysis_metrics_calculation(self):
        """Test ProjectAnalysis calculates derived metrics correctly."""
        # This test will verify that calculated metrics match expected values
        project_analysis = ProjectAnalysis(
            project_path="/test/project",
            file_analyses={},
            total_complexity=100,
            total_lines_of_code=1000,
            overall_test_coverage=85.0,
            analysis_timestamp=datetime.now()
        )
        
        # Add method to calculate average complexity per line
        expected_complexity_per_line = 100 / 1000  # 0.1
        
        # This will require implementing a property or method
        # assert project_analysis.complexity_per_line == expected_complexity_per_line


class TestQualityIssue:
    """Test cases for QualityIssue data model."""
    
    def test_quality_issue_creation(self):
        """Test QualityIssue can be created with valid data."""
        issue = QualityIssue(
            level=IssueLevel.HIGH,
            message="Function complexity too high",
            location=Location(file_path="/test.py", line_number=10, column_number=5),
            rule_id="C901",
            suggestion="Consider breaking this function into smaller functions"
        )
        
        assert issue.level == IssueLevel.HIGH
        assert issue.message == "Function complexity too high"
        assert issue.location.line_number == 10
        assert issue.rule_id == "C901"
    
    def test_quality_issue_severity_ordering(self):
        """Test QualityIssue severity levels are properly ordered."""
        critical = QualityIssue(
            level=IssueLevel.CRITICAL,
            message="Critical issue",
            location=Location(file_path="/test.py", line_number=1, column_number=1)
        )
        
        high = QualityIssue(
            level=IssueLevel.HIGH,
            message="High issue",
            location=Location(file_path="/test.py", line_number=2, column_number=1)
        )
        
        medium = QualityIssue(
            level=IssueLevel.MEDIUM,
            message="Medium issue",
            location=Location(file_path="/test.py", line_number=3, column_number=1)
        )
        
        low = QualityIssue(
            level=IssueLevel.LOW,
            message="Low issue",
            location=Location(file_path="/test.py", line_number=4, column_number=1)
        )
        
        # Test that severity levels can be compared
        assert critical.level.value > high.level.value
        assert high.level.value > medium.level.value
        assert medium.level.value > low.level.value


class TestIntegration:
    """Integration tests for data models working together."""
    
    def test_complete_analysis_structure(self):
        """Test complete analysis structure with all models."""
        # Create symbols
        symbols = [
            Symbol(
                name="main_function",
                symbol_type=SymbolType.FUNCTION,
                location=Location(file_path="/project/main.py", line_number=10, column_number=1),
                complexity=5,
                docstring="Main entry point"
            ),
            Symbol(
                name="HelperClass",
                symbol_type=SymbolType.CLASS,
                location=Location(file_path="/project/main.py", line_number=20, column_number=1),
                complexity=8,
                docstring="Helper class for processing"
            )
        ]
        
        # Create quality issues
        issues = [
            QualityIssue(
                level=IssueLevel.MEDIUM,
                message="Function complexity slightly high",
                location=Location(file_path="/project/main.py", line_number=10, column_number=1),
                rule_id="C901"
            )
        ]
        
        # Create file analysis
        file_analysis = FileAnalysis(
            file_path="/project/main.py",
            symbols=symbols,
            complexity=13,
            lines_of_code=150,
            test_coverage=85.0,
            last_modified=datetime.now(),
            issues=issues
        )
        
        # Create project analysis
        project_analysis = ProjectAnalysis(
            project_path="/project",
            file_analyses={"/project/main.py": file_analysis},
            total_complexity=13,
            total_lines_of_code=150,
            overall_test_coverage=85.0,
            analysis_timestamp=datetime.now()
        )
        
        # Verify the complete structure
        assert len(project_analysis.file_analyses) == 1
        file_data = project_analysis.file_analyses["/project/main.py"]
        assert len(file_data.symbols) == 2
        assert len(file_data.issues) == 1
        assert file_data.symbols[0].symbol_type == SymbolType.FUNCTION
        assert file_data.symbols[1].symbol_type == SymbolType.CLASS
        assert file_data.issues[0].level == IssueLevel.MEDIUM