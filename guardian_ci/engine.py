"""Core engine for Guardian-CI."""

from typing import Dict, Any, List
from pathlib import Path
import subprocess
import json
from slither import Slither
from guardian_ci.policy import Policy


class AnalysisResults:
    """Container for analysis results."""

    def __init__(self):
        self.findings = []
        self.violations = []

    def add_finding(self, finding: Dict[str, Any]) -> None:
        """Add a finding to the results."""
        self.findings.append(finding)

    def add_violation(self, violation: Dict[str, Any]) -> None:
        """Add a policy violation to the results."""
        self.violations.append(violation)

    def has_violations(self) -> bool:
        """Check if there are any policy violations."""
        return len(self.violations) > 0

    def to_json(self) -> str:
        """Convert results to JSON format."""
        return json.dumps(
            {"findings": self.findings, "violations": self.violations}, indent=2
        )

    def to_sarif(self) -> str:
        """Convert results to SARIF format."""
        # This would implement SARIF conversion
        # For now, returning a placeholder
        return json.dumps(
            {
                "version": "2.1.0",
                "runs": [
                    {
                        "tool": {"driver": {"name": "Guardian-CI", "version": "0.1.0"}},
                        "results": self.violations,
                    }
                ],
            },
            indent=2,
        )

    def __str__(self) -> str:
        """String representation of results."""
        output = "Guardian-CI Analysis Results\n"
        output += "=" * 30 + "\n"
        output += f"Findings: {len(self.findings)}\n"
        output += f"Violations: {len(self.violations)}\n"

        if self.violations:
            output += "\nPolicy Violations:\n"
            for violation in self.violations:
                output += f"  - {violation}\n"

        return output


def run_analysis(
    target_path: str, policy: Policy, verbose: bool = False
) -> AnalysisResults:
    """
    Run security analysis on the target.

    Args:
        target_path: Path to the contract or directory to analyze
        policy: Policy configuration
        verbose: Enable verbose output

    Returns:
        Analysis results
    """
    results = AnalysisResults()

    try:
        # Initialize Slither
        slither = Slither(target_path)

        # Run built-in detectors
        slither.run_detectors()

        # Process results against policy
        _evaluate_policy(slither, policy, results)

    except Exception as e:
        if verbose:
            print(f"Error during analysis: {e}")
        raise

    return results


def _evaluate_policy(slither, policy: Policy, results: AnalysisResults) -> None:
    """
    Evaluate analysis results against policy.

    Args:
        slither: Slither instance with analysis results
        policy: Policy to evaluate against
        results: Results container to populate
    """
    # This is where we would implement the actual policy evaluation logic
    # For now, we'll just add placeholder violations based on policy rules

    # Process security rules (critical - cannot be waived)
    for rule in policy.security_rules:
        # In a real implementation, we would check if this rule was violated
        # For demo purposes, we'll just add a placeholder if certain conditions are met
        if rule.severity == "error":
            violation = {
                "rule_id": rule.id,
                "rule_name": rule.name,
                "severity": rule.severity,
                "description": rule.description or "Policy violation detected",
                "type": "security",
            }
            results.add_violation(violation)

    # Process governance rules (can be waived)
    for rule in policy.governance_rules:
        # In a real implementation, we would check if this rule was violated
        # For demo purposes, we'll just add a placeholder
        violation = {
            "rule_id": rule.id,
            "rule_name": rule.name,
            "severity": rule.severity,
            "description": rule.description or "Governance violation detected",
            "type": "governance",
        }
        results.add_violation(violation)
