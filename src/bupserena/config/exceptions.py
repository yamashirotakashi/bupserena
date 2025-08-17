"""Configuration-related exceptions."""


"""Configuration-related exceptions."""
from typing import Optional, Any, Dict


class BupSerenaError(Exception):
    """Base exception for all BupSerena-related errors.
    
    Provides error context and exception chaining support.
    """
    
    def __init__(
        self, 
        message: str, 
        *,
        context: Optional[Dict[str, Any]] = None,
        cause: Optional[Exception] = None
    ) -> None:
        """Initialize base exception.
        
        Args:
            message: Error message
            context: Additional error context information
            cause: Original exception that caused this error
        """
        super().__init__(message)
        self.context = context or {}
        self.cause = cause
        
        # Support exception chaining
        if cause is not None:
            self.__cause__ = cause
    
    def __str__(self) -> str:
        """Return string representation with context."""
        base_msg = super().__str__()
        if self.context:
            context_str = ", ".join(f"{k}={v}" for k, v in self.context.items())
            return f"{base_msg} (context: {context_str})"
        return base_msg


class ModelError(BupSerenaError):
    """Base exception for model-related errors."""
    pass


class ValidationError(ModelError):
    """Exception raised when data validation fails."""
    pass


class SymbolError(ModelError):
    """Exception raised when symbol processing fails."""
    pass


class AnalysisError(BupSerenaError):
    """Base exception for analysis-related errors."""
    pass


class ParseError(AnalysisError):
    """Exception raised when parsing fails."""
    pass


class ExtractionError(AnalysisError):
    """Exception raised when symbol extraction fails."""
    pass


class MCPError(BupSerenaError):
    """Base exception for MCP-related errors."""
    pass


class MCPConnectionError(MCPError):
    """Exception raised when MCP connection fails."""
    pass


class MCPTimeoutError(MCPError):
    """Exception raised when MCP operation times out."""
    pass

class ConfigError(BupSerenaError):
    """Base exception for configuration-related errors."""


class ConfigNotFoundError(ConfigError):
    """Raised when a configuration file is not found."""


class ConfigValidationError(ConfigError):
    """Raised when configuration validation fails."""


class ConfigFormatError(ConfigError):
    """Raised when configuration file format is invalid."""
