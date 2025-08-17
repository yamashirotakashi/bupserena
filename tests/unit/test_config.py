"""Test module for config management."""

import pytest
from pathlib import Path
from typing import Dict, Any
from unittest.mock import patch, mock_open

from bupserena.config.manager import ConfigManager
from bupserena.config.exceptions import ConfigValidationError, ConfigNotFoundError


class TestConfigManager:
    """Test ConfigManager class."""

    def test_load_yaml_config(self):
        """Test loading YAML configuration file."""
        yaml_content = """
        app:
          name: bupserena
          version: "0.1.0"
        database:
          host: localhost
          port: 5432
        """
        
        with patch("builtins.open", mock_open(read_data=yaml_content)):
            with patch("pathlib.Path.exists", return_value=True):
                manager = ConfigManager()
                config = manager.load_config("config.yaml")
                
                assert config["app"]["name"] == "bupserena"
                assert config["app"]["version"] == "0.1.0"
                assert config["database"]["host"] == "localhost"
                assert config["database"]["port"] == 5432

    def test_load_json_config(self):
        """Test loading JSON configuration file."""
        json_content = '{"app": {"name": "bupserena"}, "api": {"timeout": 30}}'
        
        with patch("builtins.open", mock_open(read_data=json_content)):
            with patch("pathlib.Path.exists", return_value=True):
                manager = ConfigManager()
                config = manager.load_config("config.json")
                
                assert config["app"]["name"] == "bupserena"
                assert config["api"]["timeout"] == 30

    def test_load_nonexistent_file_raises_error(self):
        """Test loading non-existent file raises ConfigNotFoundError."""
        with patch("pathlib.Path.exists", return_value=False):
            manager = ConfigManager()
            
            with pytest.raises(ConfigNotFoundError):
                manager.load_config("nonexistent.yaml")

    def test_merge_configs(self):
        """Test merging multiple configurations."""
        base_config = {
            "app": {"name": "bupserena", "debug": False},
            "database": {"host": "localhost"}
        }
        
        override_config = {
            "app": {"debug": True, "version": "0.1.0"},
            "api": {"timeout": 30}
        }
        
        manager = ConfigManager()
        merged = manager.merge_configs(base_config, override_config)
        
        # Verify merge results
        assert merged["app"]["name"] == "bupserena"  # From base
        assert merged["app"]["debug"] is True  # Overridden
        assert merged["app"]["version"] == "0.1.0"  # New from override
        assert merged["database"]["host"] == "localhost"  # From base
        assert merged["api"]["timeout"] == 30  # New from override

    def test_environment_variable_override(self):
        """Test environment variable overrides configuration."""
        config = {"database": {"host": "localhost", "port": 5432}}
        
        with patch.dict("os.environ", {"BUPSERENA_DATABASE_HOST": "remote.host"}):
            manager = ConfigManager()
            result = manager.apply_env_overrides(config)
            
            assert result["database"]["host"] == "remote.host"
            assert result["database"]["port"] == 5432  # Unchanged

    def test_validate_config_success(self):
        """Test configuration validation with valid config."""
        config = {
            "app": {"name": "bupserena", "version": "0.1.0"},
            "database": {"host": "localhost", "port": 5432}
        }
        
        schema = {
            "app": {"name": str, "version": str},
            "database": {"host": str, "port": int}
        }
        
        manager = ConfigManager()
        # Should not raise exception
        manager.validate_config(config, schema)

    def test_validate_config_type_error(self):
        """Test configuration validation with type mismatch."""
        config = {
            "database": {"port": "invalid_port"}  # Should be int
        }
        
        schema = {
            "database": {"port": int}
        }
        
        manager = ConfigManager()
        
        with pytest.raises(ConfigValidationError):
            manager.validate_config(config, schema)

    def test_get_default_config(self):
        """Test getting default configuration."""
        manager = ConfigManager()
        defaults = manager.get_defaults()
        
        # Verify essential defaults
        assert "app" in defaults
        assert "logging" in defaults
        assert defaults["app"]["name"] == "bupserena"
        assert isinstance(defaults["logging"]["level"], str)

    def test_full_config_load_with_defaults_and_env(self):
        """Test complete configuration loading with defaults and environment."""
        yaml_content = """
        app:
          version: "0.1.0"
        database:
          host: localhost
        """
        
        env_vars = {
            "BUPSERENA_DATABASE_PORT": "3306",
            "BUPSERENA_APP_DEBUG": "true"
        }
        
        with patch("builtins.open", mock_open(read_data=yaml_content)):
            with patch("pathlib.Path.exists", return_value=True):
                with patch.dict("os.environ", env_vars):
                    manager = ConfigManager()
                    config = manager.load_full_config("config.yaml")
                    
                    # Should have defaults merged
                    assert config["app"]["name"] == "bupserena"  # From defaults
                    assert config["app"]["version"] == "0.1.0"  # From file
                    assert config["database"]["host"] == "localhost"  # From file
                    assert config["database"]["port"] == 3306  # From env
                    assert config["app"]["debug"] is True  # From env

    def test_config_path_resolution(self):
        """Test configuration file path resolution."""
        manager = ConfigManager()
        
        # Test absolute path
        abs_path = "/absolute/path/config.yaml"
        resolved = manager.resolve_config_path(abs_path)
        assert resolved == Path(abs_path)
        
        # Test relative path
        rel_path = "config.yaml"
        resolved = manager.resolve_config_path(rel_path)
        assert resolved.name == "config.yaml"
        assert resolved.is_absolute()

    def test_invalid_yaml_format_raises_error(self):
        """Test invalid YAML format raises appropriate error."""
        invalid_yaml = """
        app:
          name: bupserena
            invalid_indent: value
        """
        
        with patch("builtins.open", mock_open(read_data=invalid_yaml)):
            with patch("pathlib.Path.exists", return_value=True):
                manager = ConfigManager()
                
                with pytest.raises(ConfigValidationError):
                    manager.load_config("invalid.yaml")

    def test_invalid_json_format_raises_error(self):
        """Test invalid JSON format raises appropriate error."""
        invalid_json = '{"app": {"name": "bupserena",}}'  # Trailing comma
        
        with patch("builtins.open", mock_open(read_data=invalid_json)):
            with patch("pathlib.Path.exists", return_value=True):
                manager = ConfigManager()
                
                with pytest.raises(ConfigValidationError):
                    manager.load_config("invalid.json")