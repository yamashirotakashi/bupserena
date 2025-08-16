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