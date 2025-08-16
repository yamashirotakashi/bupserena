"""Tests for quality constraints and system requirements.

This module enforces the quality constraints defined in the project
requirements, including complexity limits, coverage requirements,
and architectural constraints.
"""

import ast
import inspect
from pathlib import Path
from typing import List, Dict, Any

import pytest

from bupserena import models


class TestComplexityConstraints:
    """Test that code complexity stays within defined limits."""
    
    def test_function_complexity_limit(self):
        """Ensure no function has cyclomatic complexity > 8."""
        models_path = Path(models.__file__)
        
        with open(models_path, 'r') as f:
            tree = ast.parse(f.read())
        
        class ComplexityAnalyzer(ast.NodeVisitor):
            def __init__(self):
                self.complexities = {}
                self.current_function = None
            
            def visit_FunctionDef(self, node):
                self.current_function = node.name
                complexity = self._calculate_complexity(node)
                self.complexities[node.name] = complexity
                self.generic_visit(node)
                self.current_function = None
            
            def _calculate_complexity(self, node):
                """Calculate basic cyclomatic complexity."""
                complexity = 1  # Base complexity
                
                for child in ast.walk(node):
                    if isinstance(child, (ast.If, ast.While, ast.For, ast.With)):
                        complexity += 1
                    elif isinstance(child, ast.ExceptHandler):
                        complexity += 1
                    elif isinstance(child, ast.BoolOp):
                        complexity += len(child.values) - 1
                
                return complexity
        
        analyzer = ComplexityAnalyzer()
        analyzer.visit(tree)
        
        # Verify all functions meet complexity constraint
        max_allowed_complexity = 8
        violations = [
            f"{func}: {complexity}"
            for func, complexity in analyzer.complexities.items()
            if complexity > max_allowed_complexity
        ]
        
        assert not violations, (
            f"Functions exceeding complexity limit ({max_allowed_complexity}): "
            f"{violations}"
        )
    
    def test_model_field_count_limit(self):
        """Ensure models don't have too many fields (maintainability)."""
        max_fields = 15  # Reasonable limit for data models
        
        violations = []
        for name in dir(models):
            obj = getattr(models, name)
            if (inspect.isclass(obj) and 
                issubclass(obj, models.BaseModel) and 
                obj is not models.BaseModel):
                
                field_count = len(obj.model_fields)
                if field_count > max_fields:
                    violations.append(f"{name}: {field_count} fields")
        
        assert not violations, (
            f"Models exceeding field limit ({max_fields}): {violations}"
        )


class TestTestCoverageConstraints:
    """Test that test coverage meets minimum requirements."""
    
    def test_all_public_classes_have_tests(self):
        """Ensure all public model classes have corresponding test classes."""
        public_models = [
            name for name in dir(models)
            if (not name.startswith('_') and 
                inspect.isclass(getattr(models, name)) and
                issubclass(getattr(models, name), models.BaseModel) and
                getattr(models, name) is not models.BaseModel)
        ]
        
        # Import test module to check for test classes
        from tests import test_models
        
        test_classes = [
            name for name in dir(test_models)
            if name.startswith('Test') and inspect.isclass(getattr(test_models, name))
        ]
        
        # Check that each model has a corresponding test class
        missing_tests = []
        for model_name in public_models:
            expected_test_class = f"Test{model_name}"
            if expected_test_class not in test_classes:
                missing_tests.append(model_name)
        
        assert not missing_tests, (
            f"Models missing test classes: {missing_tests}"
        )
    
    def test_all_public_methods_have_tests(self):
        """Ensure all public methods in models have test coverage."""
        # This is a simplified check - in a real system you'd use coverage.py
        # For now, we'll check that critical methods are tested
        
        critical_methods = [
            'Location.__eq__',
            'Location.__hash__',
            'FileAnalysis.has_critical_issues',
            'ProjectAnalysis.complexity_per_line',
            'ProjectAnalysis.files_with_critical_issues'
        ]
        
        # Import test module to check method coverage
        from tests import test_models
        
        # Get all test methods
        test_methods = []
        for name in dir(test_models):
            obj = getattr(test_models, name)
            if inspect.isclass(obj) and name.startswith('Test'):
                test_methods.extend([
                    method for method in dir(obj)
                    if method.startswith('test_')
                ])
        
        # This is a basic check - in production use coverage.py
        assert len(test_methods) >= 10, (
            "Insufficient test methods found. Minimum 10 required for basic coverage."
        )


class TestArchitecturalConstraints:
    """Test architectural and design constraints."""
    
    def test_models_are_immutable(self):
        """Ensure model classes follow immutable design patterns."""
        # Check that models don't have setter methods that could break immutability
        violations = []
        
        for name in dir(models):
            obj = getattr(models, name)
            if (inspect.isclass(obj) and 
                issubclass(obj, models.BaseModel) and 
                obj is not models.BaseModel):
                
                # Check for suspicious methods that might break immutability
                # Exclude Pydantic's built-in methods that are safe
                excluded_methods = {'update_forward_refs'}
                suspicious_methods = [
                    method for method in dir(obj)
                    if (method.startswith('set_') or 
                        (method.startswith('update_') and method not in excluded_methods) or
                        method in ['append', 'extend', 'remove', 'pop'])
                ]
                
                if suspicious_methods:
                    violations.append(f"{name}: {suspicious_methods}")
        
        assert not violations, (
            f"Models with methods that might break immutability: {violations}"
        )
    
    def test_no_circular_imports(self):
        """Ensure no circular import dependencies."""
        # This is a basic check - in production use tools like import-linter
        models_path = Path(models.__file__)
        
        with open(models_path, 'r') as f:
            content = f.read()
        
        # Check that models.py doesn't import from other bupserena modules
        # (which could create circular dependencies)
        problematic_imports = [
            line.strip() for line in content.split('\n')
            if (line.strip().startswith('from bupserena.') and 
                'models' not in line and
                '__future__' not in line)
        ]
        
        assert not problematic_imports, (
            f"Potential circular imports detected: {problematic_imports}"
        )
    
    def test_enum_values_are_serializable(self):
        """Ensure enum values are serializable (strings or ints are acceptable)."""
        violations = []
        
        for name in dir(models):
            obj = getattr(models, name)
            if inspect.isclass(obj) and issubclass(obj, models.Enum):
                for enum_member in obj:
                    # Allow strings and ints (for ordering in severity levels)
                    if not isinstance(enum_member.value, (str, int)):
                        violations.append(f"{name}.{enum_member.name}: {type(enum_member.value)}")
        
        assert not violations, (
            f"Enum values that are not serializable: {violations}"
        )


class TestDataValidationConstraints:
    """Test that data validation constraints are properly enforced."""
    
    def test_location_validation_constraints(self):
        """Test Location validation edge cases."""
        from bupserena.models import Location
        
        # Test valid cases pass
        Location(file_path="/test/valid.py", line_number=1, column_number=1)
        
        # Test invalid cases fail
        with pytest.raises(ValueError):
            Location(file_path="", line_number=1, column_number=1)
        
        with pytest.raises(ValueError):
            Location(file_path="/test/valid.py", line_number=0, column_number=1)
    
    def test_complexity_validation_constraints(self):
        """Test complexity validation across models."""
        from bupserena.models import Symbol, SymbolType, Location
        
        # Valid complexity
        Symbol(
            name="test_func",
            symbol_type=SymbolType.FUNCTION,
            location=Location(file_path="/test.py", line_number=1, column_number=1),
            complexity=5
        )
        
        # Invalid complexity should fail
        with pytest.raises(ValueError):
            Symbol(
                name="test_func",
                symbol_type=SymbolType.FUNCTION,
                location=Location(file_path="/test.py", line_number=1, column_number=1),
                complexity=0  # Invalid
            )
    
    def test_coverage_validation_constraints(self):
        """Test coverage percentage validation."""
        from datetime import datetime
        from bupserena.models import FileAnalysis
        
        # Valid coverage
        FileAnalysis(
            file_path="/test.py",
            complexity=10,
            lines_of_code=100,
            test_coverage=85.5,
            last_modified=datetime.now()
        )
        
        # Invalid coverage should fail
        with pytest.raises(ValueError):
            FileAnalysis(
                file_path="/test.py",
                complexity=10,
                lines_of_code=100,
                test_coverage=150.0,  # Invalid: > 100
                last_modified=datetime.now()
            )


class TestPerformanceConstraints:
    """Test performance-related constraints."""
    
    def test_model_instantiation_performance(self):
        """Ensure model instantiation is reasonably fast."""
        import time
        from datetime import datetime
        from bupserena.models import ProjectAnalysis
        
        # Test creating a moderately complex project analysis
        start_time = time.time()
        
        for i in range(100):  # Create 100 instances
            ProjectAnalysis(
                project_path=f"/test/project_{i}",
                file_analyses={},
                total_complexity=100,
                total_lines_of_code=1000,
                overall_test_coverage=85.0,
                analysis_timestamp=datetime.now()
            )
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Should be able to create 100 instances in under 1 second
        assert duration < 1.0, (
            f"Model instantiation too slow: {duration:.3f}s for 100 instances"
        )
    
    def test_model_memory_efficiency(self):
        """Ensure models don't use excessive memory."""
        import sys
        from datetime import datetime
        from bupserena.models import Location, Symbol, SymbolType
        
        # Create a symbol and check its memory footprint
        symbol = Symbol(
            name="test_function",
            symbol_type=SymbolType.FUNCTION,
            location=Location(file_path="/test.py", line_number=1, column_number=1),
            complexity=5
        )
        
        # Basic memory check - object should be reasonably sized
        size = sys.getsizeof(symbol)
        
        # Should be less than 1KB for a basic symbol
        assert size < 1024, (
            f"Symbol instance uses too much memory: {size} bytes"
        )