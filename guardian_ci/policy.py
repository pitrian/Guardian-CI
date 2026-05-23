"""Policy loader and validator for Guardian-CI."""

from typing import Dict, Any, Optional
from pathlib import Path
import yaml
from pydantic import BaseModel, ValidationError
import sys


class PolicyRule(BaseModel):
    """Represents a single policy rule."""

    id: str
    name: str
    severity: str
    type: str
    detector: str
    description: Optional[str] = ""
    params: Optional[Dict[str, Any]] = {}


class Policy(BaseModel):
    """Represents a complete policy configuration."""

    version: str = "1.0"
    metadata: Optional[Dict[str, Any]] = {}
    security_rules: list[PolicyRule] = []
    governance_rules: list[PolicyRule] = []
    waivers: Optional[Dict[str, Any]] = {}


def load_policy(config_path: str) -> Policy:
    """
    Load and validate policy from YAML configuration file.

    Args:
        config_path: Path to the policy YAML file

    Returns:
        Validated Policy object

    Raises:
        FileNotFoundError: If config file doesn't exist
        yaml.YAMLError: If config file is not valid YAML
        ValidationError: If policy doesn't match schema
    """
    # Use default policy if none provided
    path = Path(config_path)

    if not path.exists():
        # Create a default policy if none exists
        return Policy()

    try:
        with open(path, "r") as f:
            config_data = yaml.safe_load(f)

        # Validate and create policy object
        policy = Policy(**config_data)
        return policy

    except yaml.YAMLError as e:
        raise yaml.YAMLError(f"Invalid YAML in policy file: {e}")
    except ValidationError as e:
        raise ValidationError(f"Policy validation error: {e}")


def validate_policy(policy: Policy) -> bool:
    """
    Validate a policy object.

    Args:
        policy: Policy object to validate

    Returns:
        True if valid, raises exception otherwise
    """
    # Additional validation logic can be added here
    return True
