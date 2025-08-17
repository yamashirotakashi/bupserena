# Exception Test File Content

```python
"""Test suite for BupSerena exception hierarchy."""
import pytest
from typing import Dict, Any

from bupserena.config.exceptions import (
    BupSerenaError,
    ModelError,
    ValidationError,
    SymbolError,
    AnalysisError,
    ParseError,
    ExtractionError,
    MCPError,
    MCPConnectionError,
    MCPTimeoutError,
    ConfigError,
    ConfigNotFoundError,
    ConfigValidationError,
    ConfigFormatError,
)


class TestBupSerenaErrorBase:
    """Test base exception class functionality."""
    
    def test_basic_initialization(self) -> None:
        """Test basic exception initialization."""
        error = BupSerenaError("Test error")
        assert str(error) == "Test error"
        assert error.context == {}
        assert error.cause is None
    
    def test_context_initialization(self) -> None:
        """Test exception with context information."""
        context = {"file": "test.py", "line": 42}
        error = BupSerenaError("Test error", context=context)
        assert error.context == context
        assert "file=test.py" in str(error)
        assert "line=42" in str(error)
    
    def test_cause_initialization(self) -> None:
        """Test exception chaining."""
        original = ValueError("Original error")
        error = BupSerenaError("Wrapper error", cause=original)
        assert error.cause == original
        assert error.__cause__ == original
    
    def test_full_initialization(self) -> None:
        """Test exception with context and cause."""
        original = ValueError("Original error")
        context = {"operation": "parse"}
        error = BupSerenaError("Parse failed", context=context, cause=original)
        
        assert error.context == context
        assert error.cause == original
        assert error.__cause__ == original
        assert "operation=parse" in str(error)


class TestExceptionHierarchy:
    """Test exception inheritance hierarchy."""
    
    def test_model_error_inheritance(self) -> None:
        """Test ModelError inherits from BupSerenaError."""
        error = ModelError("Model error")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ModelError)
    
    def test_validation_error_inheritance(self) -> None:
        """Test ValidationError inherits from ModelError."""
        error = ValidationError("Validation failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ModelError)
        assert isinstance(error, ValidationError)
    
    def test_symbol_error_inheritance(self) -> None:
        """Test SymbolError inherits from ModelError.""" 
        error = SymbolError("Symbol processing failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ModelError)
        assert isinstance(error, SymbolError)
    
    def test_analysis_error_inheritance(self) -> None:
        """Test AnalysisError inherits from BupSerenaError."""
        error = AnalysisError("Analysis failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, AnalysisError)
    
    def test_parse_error_inheritance(self) -> None:
        """Test ParseError inherits from AnalysisError."""
        error = ParseError("Parse failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, AnalysisError)
        assert isinstance(error, ParseError)
    
    def test_extraction_error_inheritance(self) -> None:
        """Test ExtractionError inherits from AnalysisError."""
        error = ExtractionError("Extraction failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, AnalysisError)
        assert isinstance(error, ExtractionError)
    
    def test_mcp_error_inheritance(self) -> None:
        """Test MCPError inherits from BupSerenaError."""
        error = MCPError("MCP operation failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, MCPError)
    
    def test_mcp_connection_error_inheritance(self) -> None:
        """Test MCPConnectionError inherits from MCPError."""
        error = MCPConnectionError("Connection failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, MCPError)
        assert isinstance(error, MCPConnectionError)
    
    def test_mcp_timeout_error_inheritance(self) -> None:
        """Test MCPTimeoutError inherits from MCPError."""
        error = MCPTimeoutError("Operation timed out")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, MCPError)
        assert isinstance(error, MCPTimeoutError)
    
    def test_config_error_inheritance(self) -> None:
        """Test ConfigError inherits from BupSerenaError."""
        error = ConfigError("Configuration error")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ConfigError)
    
    def test_config_not_found_error_inheritance(self) -> None:
        """Test ConfigNotFoundError inherits from ConfigError."""
        error = ConfigNotFoundError("Config file not found")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ConfigError)
        assert isinstance(error, ConfigNotFoundError)
    
    def test_config_validation_error_inheritance(self) -> None:
        """Test ConfigValidationError inherits from ConfigError."""
        error = ConfigValidationError("Config validation failed")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ConfigError)
        assert isinstance(error, ConfigValidationError)
    
    def test_config_format_error_inheritance(self) -> None:
        """Test ConfigFormatError inherits from ConfigError."""
        error = ConfigFormatError("Invalid config format")
        assert isinstance(error, BupSerenaError)
        assert isinstance(error, ConfigError)
        assert isinstance(error, ConfigFormatError)


class TestExceptionChaining:
    """Test exception chaining functionality."""
    
    def test_chain_with_context(self) -> None:
        """Test exception chaining with context preservation."""
        original = ValueError("Original error")
        context = {"file": "test.py", "operation": "parse"}
        
        wrapper = BupSerenaError("Wrapped error", context=context, cause=original)
        
        assert wrapper.__cause__ == original
        assert wrapper.cause == original
        assert wrapper.context == context
        assert "operation=parse" in str(wrapper)
    
    def test_nested_exception_chain(self) -> None:
        """Test multiple levels of exception chaining."""
        level1 = ValueError("Level 1 error")
        level2 = ModelError("Level 2 error", cause=level1)
        level3 = ValidationError("Level 3 error", cause=level2)
        
        assert level3.__cause__ == level2
        assert level2.__cause__ == level1
        assert level3.cause == level2
        assert level2.cause == level1
    
    def test_exception_context_inheritance(self) -> None:
        """Test that specialized exceptions inherit context functionality."""
        context = {"file": "model.py", "line": 123}
        original = KeyError("Missing key")
        
        error = ValidationError("Validation failed", context=context, cause=original)
        
        assert error.context == context
        assert error.cause == original
        assert error.__cause__ == original
        assert "file=model.py" in str(error)
        assert "line=123" in str(error)


class TestExceptionUsage:
    """Test practical exception usage scenarios."""
    
    def test_model_validation_scenario(self) -> None:
        """Test typical model validation error scenario."""
        try:
            raise ValidationError(
                "Symbol name validation failed",
                context={"field": "name", "value": "", "constraint": "non-empty"}
            )
        except ValidationError as e:
            assert isinstance(e, ModelError)
            assert isinstance(e, BupSerenaError)
            assert e.context["field"] == "name"
            assert e.context["constraint"] == "non-empty"
    
    def test_mcp_connection_scenario(self) -> None:
        """Test typical MCP connection error scenario."""
        original_error = ConnectionError("Connection refused")
        
        try:
            raise MCPConnectionError(
                "Failed to connect to MCP server",
                context={"server": "serena", "port": 8080},
                cause=original_error
            )
        except MCPConnectionError as e:
            assert isinstance(e, MCPError)
            assert isinstance(e, BupSerenaError)
            assert e.context["server"] == "serena"
            assert e.__cause__ == original_error
    
    def test_config_loading_scenario(self) -> None:
        """Test typical config loading error scenario."""
        try:
            raise ConfigNotFoundError(
                "Configuration file not found",
                context={"path": "/path/to/config.yml", "search_paths": ["/etc", "/home"]}
            )
        except ConfigNotFoundError as e:
            assert isinstance(e, ConfigError)
            assert isinstance(e, BupSerenaError)
            assert e.context["path"] == "/path/to/config.yml"
            assert isinstance(e.context["search_paths"], list)


class TestExceptionCompatibility:
    """Test exception compatibility with standard Python exception handling."""
    
    def test_standard_exception_interface(self) -> None:
        """Test that exceptions work with standard exception handling."""
        error = BupSerenaError("Test error")
        
        # Should work with standard exception operations
        assert str(error) == "Test error"
        assert repr(error) == "BupSerenaError('Test error')"
        
        # Should be truthy
        assert bool(error) is True
    
    def test_exception_args_property(self) -> None:
        """Test that exceptions preserve args property."""
        message = "Test error message"
        error = BupSerenaError(message)
        
        assert error.args == (message,)
        assert error.args[0] == message
    
    def test_exception_with_multiple_args(self) -> None:
        """Test exception behavior with multiple arguments."""
        error = ValidationError("Validation failed")
        
        # Standard exception interface should still work
        assert len(error.args) == 1
        assert error.args[0] == "Validation failed"


if __name__ == "__main__":
    pytest.main([__file__])
```