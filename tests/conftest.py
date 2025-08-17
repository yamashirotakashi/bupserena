"""Pytest configuration and fixtures for BupSerena tests."""

import pytest
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime

# Test fixtures for basic data models
@pytest.fixture
def sample_location():
    """Sample Location data for testing."""
    return {
        "file_path": "/test/sample.py",
        "line_number": 42,
        "column_number": 10
    }

@pytest.fixture
def sample_location_with_offset():
    """Sample Location data with offset for testing."""
    return {
        "file_path": "/test/sample.py",
        "line_number": 42,
        "column_number": 10,
        "offset": 1250
    }

@pytest.fixture
def sample_symbol():
    """Sample Symbol data for testing."""
    return {
        "name": "test_function",
        "symbol_type": "function",
        "location": {
            "file_path": "/test/sample.py",
            "line_number": 42,
            "column_number": 10
        },
        "docstring": "A test function",
        "signature": "def test_function(param: str) -> bool:",
        "complexity": 3,
        "dependencies": ["another_function"],
        "references": ["main.py:15", "utils.py:23"]
    }

@pytest.fixture
def sample_file_analysis():
    """Sample FileAnalysis data for testing."""
    return {
        "file_path": "/test/sample.py",
        "symbols": [],
        "complexity": 15,
        "lines_of_code": 100,
        "test_coverage": 85.5,
        "last_modified": datetime.now(),
        "issues": []
    }

@pytest.fixture
def sample_project_analysis():
    """Sample ProjectAnalysis data for testing."""
    return {
        "project_path": "/test/project",
        "file_analyses": {},
        "total_complexity": 150,
        "total_lines_of_code": 1000,
        "overall_test_coverage": 90.0,
        "analysis_timestamp": datetime.now(),
        "quality_metrics": {}
    }

@pytest.fixture
def test_project_path(tmp_path: Path) -> Path:
    """Create a temporary test project structure."""
    project_path = tmp_path / "test_project"
    project_path.mkdir()
    
    # Create sample Python files
    (project_path / "__init__.py").write_text("")
    (project_path / "main.py").write_text("""
def main():
    '''Main function'''
    print("Hello, World!")
    return True

def helper_function(x: int) -> int:
    '''Helper function'''
    return x * 2
""")
    
    (project_path / "utils.py").write_text("""
class UtilityClass:
    '''Utility class'''
    
    def method_one(self) -> str:
        '''Method one'''
        return "one"
    
    def method_two(self, param: str) -> str:
        '''Method two'''
        return f"two: {param}"
""")
    
    return project_path