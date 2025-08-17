"""Core data models for BupSerena code analysis system.

This module defines the fundamental data structures used throughout the system
for representing code symbols, file analyses, and project-level metrics.

Design principles:
- Immutable data structures using Pydantic models
- Strict validation to ensure data integrity
- Type safety and comprehensive documentation
- Extensible design for future requirements
"""

from __future__ import annotations

import re
from datetime import datetime
from enum import Enum, IntEnum

from pydantic import BaseModel, Field, field_validator


class SymbolType(Enum):
    """Types of code symbols that can be analyzed."""

    FUNCTION = "function"
    METHOD = "method"
    CLASS = "class"
    VARIABLE = "variable"
    CONSTANT = "constant"
    MODULE = "module"
    PROPERTY = "property"
    ASYNC_FUNCTION = "async_function"
    ASYNC_METHOD = "async_method"
    LAMBDA = "lambda"
    DECORATOR = "decorator"


class IssueLevel(IntEnum):
    """Severity levels for quality issues (ordered by severity)."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

# Import typing for Optional
from typing import Optional, Any


class Location(BaseModel):
    """Represents a specific location in source code.

    This model provides precise location information for symbols,
    issues, and other code elements.
    """

    file_path: str = Field(
        ...,
        description="Absolute or relative path to the source file"
    )
    line_number: int = Field(
        ...,
        gt=0,
        description="Line number (1-based indexing)"
    )
    column_number: int = Field(
        ...,
        gt=0,
        description="Column number (1-based indexing)"
    )
    offset: Optional[int] = Field(
        None,
        ge=0,
        description="Character offset from beginning of file (0-based)"
    )

    @field_validator('file_path')
    @classmethod
    def validate_file_path(cls, v: str) -> str:
        """Validate that file path is not empty and follows basic conventions."""
        if not v or not v.strip():
            raise ValueError("File path cannot be empty")

        # Basic path validation - ensure it's a reasonable file path
        if not re.match(r'^[^<>:"|?*\x00-\x1f]*\.(py|pyi)$', v.split('/')[-1]):
            # Allow only Python files for now
            if not v.endswith(('.py', '.pyi')):
                raise ValueError("File path must point to a Python file (.py or .pyi)")

        return v.strip()

    def __eq__(self, other: object) -> bool:
        """Check equality based on all location components."""
        if not isinstance(other, Location):
            return False
        return (
            self.file_path == other.file_path and
            self.line_number == other.line_number and
            self.column_number == other.column_number and
            self.offset == other.offset
        )

    def __hash__(self) -> int:
        """Allow Location to be used as dictionary keys."""
        return hash((self.file_path, self.line_number, self.column_number, self.offset))

    def __str__(self) -> str:
        """Human-readable string representation."""
        if self.offset is not None:
            return f"{self.file_path}:{self.line_number}:{self.column_number}@{self.offset}"
        return f"{self.file_path}:{self.line_number}:{self.column_number}"

    def __repr__(self) -> str:
        """Developer-friendly string representation."""
        if self.offset is not None:
            return (
                f"Location(file_path='{self.file_path}', "
                f"line_number={self.line_number}, "
                f"column_number={self.column_number}, "
                f"offset={self.offset})"
            )
        return (
            f"Location(file_path='{self.file_path}', "
            f"line_number={self.line_number}, "
            f"column_number={self.column_number})"
        )


class Symbol(BaseModel):
    """Represents a code symbol (function, class, method, etc.).

    This is a core model that captures detailed information about
    individual code elements for analysis and documentation.
    """

    name: str = Field(
        ...,
        description="Name of the symbol"
    )
    symbol_type: SymbolType = Field(
        ...,
        description="Type of the symbol (function, class, etc.)"
    )
    location: Location = Field(
        ...,
        description="Location of the symbol in source code"
    )
    docstring: str | None = Field(
        None,
        description="Docstring or documentation for the symbol"
    )
    signature: str | None = Field(
        None,
        description="Function/method signature or class definition"
    )
    complexity: int = Field(
        1,
        ge=1,
        description="Cyclomatic complexity score (minimum 1)"
    )
    dependencies: list[str] = Field(
        default_factory=list,
        description="List of symbols this symbol depends on"
    )
    references: list[str] = Field(
        default_factory=list,
        description="List of locations where this symbol is referenced"
    )
    children: list['Symbol'] = Field(
        default_factory=list,
        description="Child symbols (for hierarchical structures like class methods)"
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional metadata (LSP kind, decorators, annotations, etc.)"
    )

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Validate symbol name follows Python naming conventions."""
        if not v or not v.strip():
            raise ValueError("Symbol name cannot be empty")

        name = v.strip()

        # Basic Python identifier validation
        if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', name):
            raise ValueError(
                f"Symbol name '{name}' is not a valid Python identifier"
            )

        return name

    @field_validator('signature')
    @classmethod
    def validate_signature(cls, v: str | None) -> str | None:
        """Validate and clean up the signature string."""
        if v is None:
            return v

        signature = v.strip()
        if not signature:
            return None

        # Basic validation that signature looks reasonable
        if len(signature) > 1000:  # Prevent extremely long signatures
            raise ValueError("Signature is too long (max 1000 characters)")

        return signature

    @field_validator('dependencies')
    @classmethod
    def validate_dependencies(cls, v: list[str]) -> list[str]:
        """Validate and clean dependencies list."""
        if not v:
            return []
        
        # Filter out empty strings and strip whitespace
        cleaned = [dep.strip() for dep in v if dep and dep.strip()]
        return cleaned

    def __str__(self) -> str:
        """Return human-readable string representation."""
        return (
            f"{self.name} ({self.symbol_type.value}) "
            f"[{self.location.file_path}:{self.location.line_number}] "
            f"complexity={self.complexity}"
        )

    def __repr__(self) -> str:
        """Return detailed string representation for debugging."""
        return (
            f"Symbol(name='{self.name}', "
            f"symbol_type={self.symbol_type}, "
            f"location='{self.location.file_path}:{self.location.line_number}', "
            f"complexity={self.complexity}, "
            f"children={len(self.children)})"
        )

    def find_symbols_recursive(self, name: str) -> list['Symbol']:
        """Recursively search for symbols by name in this symbol and its children.
        
        Args:
            name: Name of the symbol to search for
            
        Returns:
            List of symbols matching the given name
        """
        found = []
        
        # Check current symbol
        if self.name == name:
            found.append(self)
        
        # Recursively search children
        for child in self.children:
            found.extend(child.find_symbols_recursive(name))
        
        return found

    def calculate_total_complexity(self) -> int:
        """Calculate total complexity including all child symbols.
        
        Returns:
            Sum of complexity for this symbol and all its children
        """
        total = self.complexity
        
        for child in self.children:
            total += child.calculate_total_complexity()
        
        return total


# Rebuild the Symbol model to handle forward references
Symbol.model_rebuild()


class QualityIssue(BaseModel):
    """Represents a code quality issue or violation.

    This model captures issues found during static analysis,
    including linting violations, complexity warnings, etc.
    """

    level: IssueLevel = Field(
        ...,
        description="Severity level of the issue"
    )
    message: str = Field(
        ...,
        description="Human-readable description of the issue"
    )
    location: Location = Field(
        ...,
        description="Location where the issue was found"
    )
    rule_id: str | None = Field(
        None,
        description="Identifier for the violated rule (e.g., 'C901', 'E501')"
    )
    suggestion: str | None = Field(
        None,
        description="Suggested fix or improvement"
    )

    @field_validator('message')
    @classmethod
    def validate_message(cls, v: str) -> str:
        """Validate that message is not empty."""
        if not v or not v.strip():
            raise ValueError("Issue message cannot be empty")
        return v.strip()


class FileAnalysis(BaseModel):
    """Represents the complete analysis of a single source file.

    This model aggregates all analysis results for a file,
    including symbols, metrics, and quality issues.
    """

    file_path: str = Field(
        ...,
        description="Path to the analyzed file"
    )
    symbols: list[Symbol] = Field(
        default_factory=list,
        description="All symbols found in the file"
    )
    complexity: int = Field(
        0,
        ge=0,
        description="Total cyclomatic complexity of the file"
    )
    lines_of_code: int = Field(
        0,
        ge=0,
        description="Number of lines of code (excluding comments/blank)"
    )
    test_coverage: float = Field(
        0.0,
        ge=0.0,
        le=100.0,
        description="Test coverage percentage (0-100)"
    )
    last_modified: datetime = Field(
        ...,
        description="Last modification timestamp of the file"
    )
    issues: list[QualityIssue] = Field(
        default_factory=list,
        description="Quality issues found in the file"
    )

    @field_validator('file_path')
    @classmethod
    def validate_file_path(cls, v: str) -> str:
        """Validate file path is not empty."""
        if not v or not v.strip():
            raise ValueError("File path cannot be empty")
        return v.strip()

    @property
    def has_critical_issues(self) -> bool:
        """Check if file has any critical quality issues."""
        return any(issue.level == IssueLevel.CRITICAL for issue in self.issues)

    @property
    def issue_count_by_level(self) -> dict[IssueLevel, int]:
        """Get count of issues grouped by severity level."""
        counts = dict.fromkeys(IssueLevel, 0)
        for issue in self.issues:
            counts[issue.level] += 1
        return counts


class ProjectAnalysis(BaseModel):
    """Represents the complete analysis of a project.

    This is the top-level model that aggregates all file analyses
    and provides project-wide metrics and insights.
    """

    project_path: str = Field(
        ...,
        description="Root path of the analyzed project"
    )
    file_analyses: dict[str, FileAnalysis] = Field(
        default_factory=dict,
        description="Analysis results for each file in the project"
    )
    total_complexity: int = Field(
        0,
        ge=0,
        description="Sum of complexity across all files"
    )
    total_lines_of_code: int = Field(
        0,
        ge=0,
        description="Total lines of code across all files"
    )
    overall_test_coverage: float = Field(
        0.0,
        ge=0.0,
        le=100.0,
        description="Overall test coverage percentage"
    )
    analysis_timestamp: datetime = Field(
        ...,
        description="When this analysis was performed"
    )
    quality_metrics: dict[str, int | float | str] = Field(
        default_factory=dict,
        description="Additional quality metrics and scores"
    )

    @field_validator('project_path')
    @classmethod
    def validate_project_path(cls, v: str) -> str:
        """Validate project path is not empty."""
        if not v or not v.strip():
            raise ValueError("Project path cannot be empty")
        return v.strip()

    @property
    def file_count(self) -> int:
        """Get total number of analyzed files."""
        return len(self.file_analyses)

    @property
    def total_symbols(self) -> int:
        """Get total number of symbols across all files."""
        return sum(len(analysis.symbols) for analysis in self.file_analyses.values())

    @property
    def complexity_per_line(self) -> float:
        """Calculate average complexity per line of code."""
        if self.total_lines_of_code == 0:
            return 0.0
        return self.total_complexity / self.total_lines_of_code

    @property
    def files_with_critical_issues(self) -> list[str]:
        """Get list of files that have critical quality issues."""
        return [
            file_path for file_path, analysis in self.file_analyses.items()
            if analysis.has_critical_issues
        ]

    @property
    def total_issues_by_level(self) -> dict[IssueLevel, int]:
        """Get total count of issues across all files by severity level."""
        total_counts = dict.fromkeys(IssueLevel, 0)
        for analysis in self.file_analyses.values():
            file_counts = analysis.issue_count_by_level
            for level, count in file_counts.items():
                total_counts[level] += count
        return total_counts


# Type aliases for convenience
SymbolCollection = list[Symbol]
FileAnalysisCollection = dict[str, FileAnalysis]
QualityIssueCollection = list[QualityIssue]

# Export all public models
__all__ = [
    "Location",
    "Symbol",
    "SymbolType",
    "QualityIssue",
    "IssueLevel",
    "FileAnalysis",
    "ProjectAnalysis",
    "SymbolCollection",
    "FileAnalysisCollection",
    "QualityIssueCollection",
]
