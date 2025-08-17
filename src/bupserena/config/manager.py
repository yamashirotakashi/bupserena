"""Configuration manager for BupSerena."""

import json
import os
from pathlib import Path
from typing import Dict, Any, Union

import yaml

from .exceptions import ConfigNotFoundError, ConfigValidationError, ConfigFormatError


class ConfigManager:
    """Manages configuration loading, validation, and merging."""

    def __init__(self):
        """Initialize ConfigManager."""
        self._env_prefix = "BUPSERENA"

    def load_config(self, config_path: Union[str, Path]) -> Dict[str, Any]:
        """Load configuration from a file.

        Args:
            config_path: Path to the configuration file

        Returns:
            Loaded configuration dictionary

        Raises:
            ConfigNotFoundError: If the file doesn't exist
            ConfigValidationError: If the file format is invalid
        """
        path = Path(config_path)

        if not path.exists():
            raise ConfigNotFoundError(f"Configuration file not found: {path}")

        try:
            with open(path, "r", encoding="utf-8") as f:
                if path.suffix.lower() in [".yaml", ".yml"]:
                    return yaml.safe_load(f) or {}
                if path.suffix.lower() == ".json":
                    return json.load(f)
                raise ConfigFormatError(f"Unsupported file format: {path.suffix}")
        except (yaml.YAMLError, json.JSONDecodeError) as e:
            raise ConfigValidationError(f"Invalid configuration format in {path}: {e}") from e
        except Exception as e:
            raise ConfigValidationError(f"Error reading configuration from {path}: {e}") from e

    def merge_configs(
        self, base: Dict[str, Any], override: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Merge two configuration dictionaries.

        Args:
            base: Base configuration
            override: Override configuration

        Returns:
            Merged configuration dictionary
        """
        result = base.copy()

        for key, value in override.items():
            if (
                key in result
                and isinstance(result[key], dict)
                and isinstance(value, dict)
            ):
                result[key] = self.merge_configs(result[key], value)
            else:
                result[key] = value

        return result

    def apply_env_overrides(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """Apply environment variable overrides to configuration.

        Args:
            config: Configuration dictionary

        Returns:
            Configuration with environment overrides applied
        """
        result = config.copy()

        # Look for environment variables with our prefix
        for key, value in os.environ.items():
            if key.startswith(f"{self._env_prefix}_"):
                # Convert BUPSERENA_DATABASE_HOST to ['database', 'host']
                config_path = key[len(self._env_prefix) + 1 :].lower().split("_")

                # Convert string values to appropriate types
                converted_value = self._convert_env_value(value)

                # Apply to nested configuration
                self._set_nested_value(result, config_path, converted_value)

        return result

    def _convert_env_value(self, value: str) -> Any:
        """Convert environment variable string to appropriate type."""
        # Try boolean conversion
        if value.lower() in ("true", "1", "yes", "on"):
            return True
        if value.lower() in ("false", "0", "no", "off"):
            return False

        # Try integer conversion
        try:
            return int(value)
        except ValueError:
            pass

        # Try float conversion
        try:
            return float(value)
        except ValueError:
            pass

        # Return as string
        return value

    def _set_nested_value(self, config: Dict[str, Any], path: list, value: Any) -> None:
        """Set a value in nested configuration dictionary."""
        current = config

        for key in path[:-1]:
            if key not in current:
                current[key] = {}
            elif not isinstance(current[key], dict):
                current[key] = {}
            current = current[key]

        current[path[-1]] = value

    def validate_config(self, config: Dict[str, Any], schema: Dict[str, Any]) -> None:
        """Validate configuration against a schema.

        Args:
            config: Configuration to validate
            schema: Schema to validate against

        Raises:
            ConfigValidationError: If validation fails
        """
        self._validate_dict(config, schema, "")

    def _validate_dict(
        self, config: Dict[str, Any], schema: Dict[str, Any], path: str
    ) -> None:
        """Recursively validate dictionary against schema."""
        for key, expected_type in schema.items():
            current_path = f"{path}.{key}" if path else key

            if key not in config:
                raise ConfigValidationError(f"Missing required key: {current_path}")

            if isinstance(expected_type, dict):
                if not isinstance(config[key], dict):
                    raise ConfigValidationError(
                        f"Expected dict for {current_path}, got {type(config[key]).__name__}"
                    )
                self._validate_dict(config[key], expected_type, current_path)
            elif isinstance(expected_type, type):
                if not isinstance(config[key], expected_type):
                    raise ConfigValidationError(
                        f"Expected {expected_type.__name__} for {current_path}, "
                        f"got {type(config[key]).__name__}"
                    )

    def get_defaults(self) -> Dict[str, Any]:
        """Get default configuration.

        Returns:
            Default configuration dictionary
        """
        return {
            "app": {"name": "bupserena", "version": "0.1.0", "debug": False},
            "logging": {
                "level": "INFO",
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            },
            "database": {
                "host": "localhost",
                "port": 5432,
                "name": "bupserena",
                "pool_size": 10,
                "timeout": 30,
            },
            "mcp": {"timeout": 5.0, "retry_count": 3, "batch_size": 100},
        }

    def load_full_config(self, config_path: Union[str, Path]) -> Dict[str, Any]:
        """Load full configuration with defaults and environment overrides.

        Args:
            config_path: Path to the configuration file

        Returns:
            Complete configuration dictionary
        """
        # Start with defaults
        config = self.get_defaults()

        # Merge with file configuration
        if Path(config_path).exists():
            file_config = self.load_config(config_path)
            config = self.merge_configs(config, file_config)

        # Apply environment overrides
        config = self.apply_env_overrides(config)

        return config

    def resolve_config_path(self, config_path: Union[str, Path]) -> Path:
        """Resolve configuration file path.

        Args:
            config_path: Configuration file path

        Returns:
            Resolved absolute path
        """
        path = Path(config_path)

        if path.is_absolute():
            return path

        # Make relative to current working directory
        return Path.cwd() / path
