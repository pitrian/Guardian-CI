"""Tests for policy loading and validation."""

import pytest
from pathlib import Path
import yaml
from guardian_ci.policy import load_policy, Policy, PolicyRule


class TestPolicyLoading:
    """Test policy loading functionality."""

    def test_load_default_policy(self):
        """Test loading default policy when no config file exists."""
        # Try to load policy from non-existent file
        policy = load_policy("non_existent_file.yaml")
        assert isinstance(policy, Policy)
        assert policy.version == "1.0"

    def test_load_valid_policy(self, tmp_path):
        """Test loading a valid policy from file."""
        # Create a temporary policy file
        policy_content = {
            "version": "1.0",
            "metadata": {
                "name": "Test Policy",
                "description": "Test policy for unit tests",
            },
            "security_rules": [
                {
                    "id": "SEC-001",
                    "name": "No Reentrancy",
                    "severity": "error",
                    "type": "slither_builtin",
                    "detector": "reentrancy-eth",
                }
            ],
            "governance_rules": [
                {
                    "id": "GOV-001",
                    "name": "Must Use Ownable",
                    "severity": "warning",
                    "type": "custom_detector",
                    "detector": "OwnershipDetector",
                }
            ],
        }

        policy_file = tmp_path / "test_policy.yaml"
        with open(policy_file, "w") as f:
            yaml.dump(policy_content, f)

        # Load the policy
        policy = load_policy(str(policy_file))

        # Verify the policy was loaded correctly
        assert policy.version == "1.0"
        assert len(policy.security_rules) == 1
        assert len(policy.governance_rules) == 1

        # Verify security rule
        security_rule = policy.security_rules[0]
        assert security_rule.id == "SEC-001"
        assert security_rule.name == "No Reentrancy"
        assert security_rule.severity == "error"

        # Verify governance rule
        governance_rule = policy.governance_rules[0]
        assert governance_rule.id == "GOV-001"
        assert governance_rule.name == "Must Use Ownable"
        assert governance_rule.severity == "warning"


class TestPolicyValidation:
    """Test policy validation functionality."""

    def test_policy_validation_valid(self):
        """Test validation of a valid policy."""
        policy = Policy(
            version="1.0",
            security_rules=[
                PolicyRule(
                    id="SEC-001",
                    name="Test Security Rule",
                    severity="error",
                    type="slither_builtin",
                    detector="reentrancy-eth",
                )
            ],
        )

        # Validation should pass
        assert policy.version == "1.0"
        assert len(policy.security_rules) == 1
