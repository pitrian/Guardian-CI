"""Command line interface for Guardian-CI."""

import click
import sys
from pathlib import Path
from typing import Optional

from guardian_ci.policy import load_policy
from guardian_ci.engine import run_analysis


@click.command()
@click.argument("target", type=click.Path(exists=True), required=False)
@click.option(
    "--config",
    "-c",
    type=click.Path(exists=True),
    help="Path to policy configuration file",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(),
    help="Output file for results (default: stdout)",
)
@click.option(
    "--format",
    "-f",
    type=click.Choice(["text", "json", "sarif"]),
    default="text",
    help="Output format",
)
@click.option("--verbose", "-v", is_flag=True, help="Enable verbose output")
@click.version_option()
def main(
    target: Optional[str],
    config: Optional[str],
    output: Optional[str],
    format: str,
    verbose: bool,
) -> None:
    """
    Guardian-CI: Automated Security Governance System.

    TARGET is the path to the Solidity contract or directory to analyze.
    If not provided, analyzes the current directory.
    """
    try:
        # Use default policy if none provided
        policy_path = config or "guardian-policy.yaml"
        policy = load_policy(policy_path)

        # Use current directory if no target provided
        target_path = target or "."

        # Run analysis
        results = run_analysis(target_path, policy, verbose)

        # Output results
        _output_results(results, format, output)

        # Exit with error code if there are violations
        if results.has_violations():
            sys.exit(1)
        else:
            sys.exit(0)

    except FileNotFoundError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


def _output_results(results: dict, format: str, output_file: Optional[str]) -> None:
    """Output results in the specified format."""
    if format == "json":
        output = results.to_json()
    elif format == "sarif":
        output = results.to_sarif()
    else:
        output = str(results)

    if output_file:
        Path(output_file).write_text(output)
    else:
        click.echo(output)


if __name__ == "__main__":
    main()
