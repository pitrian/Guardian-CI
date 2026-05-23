# Guardian-CI: Automated Security Governance System

Guardian-CI is an advanced security governance system that goes beyond basic vulnerability scanning to enforce organizational policies and coding standards through automated CI/CD integration.

## Features

- **Policy-as-Code**: Define security and governance rules in YAML configuration files
- **Custom Detectors**: Extensible framework for organization-specific governance rules
- **Two-Tier Governance**: Separation of critical security issues (non-waivable) and organizational standards (waivable)
- **SARIF Integration**: GitHub Code Scanning integration for detailed findings
- **Waiver System**: Justified exceptions with expiration dates
- **Multiple Output Formats**: Text, JSON, and SARIF output formats

## Installation

### Prerequisites

- Python 3.10+
- Poetry (for dependency management)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/your-org/guardian-ci.git
   cd guardian-ci
   ```

2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```

3. Activate the virtual environment:
   ```bash
   poetry shell
   ```

## Usage

### Basic Usage

Run Guardian-CI on a Solidity contract or directory:

```bash
# Analyze current directory
guardian-ci

# Analyze specific contract
guardian-ci path/to/contract.sol

# Use custom policy file
guardian-ci --config my-policy.yaml
```

### Output Formats

```bash
# Text output (default)
guardian-ci

# JSON output
guardian-ci --format json --output results.json

# SARIF output for GitHub integration
guardian-ci --format sarif --output results.sarif
```

## Configuration

Create a `guardian-policy.yaml` file in your project root:

```yaml
version: "1.0"
metadata:
  name: "Organization Security Policy"
  severity_threshold: error

security_rules:  # Critical - cannot be waived
  - id: "SEC-001"
    name: "No Reentrancy"
    severity: error
    type: slither_builtin
    detector: "reentrancy-eth"

governance_rules:  # Standards - can be waived
  - id: "GOV-001"
    name: "Access Control Required"
    severity: error
    type: custom_detector
    detector: "AccessControlDetector"
```

## Architecture

```
guardian-ci/
├── guardian_ci/           # Core package
│   ├── cli.py             # Command line interface
│   ├── policy.py          # Policy loader and validator
│   ├── engine.py          # Analysis engine
│   ├── detectors/         # Custom governance detectors
│   └── reporters/         # Output formatters
├── policies/              # Policy templates
├── tests/                 # Test suite
├── .github/workflows/     # GitHub Actions
└── pyproject.toml         # Project configuration
```

## Development

### Adding Custom Detectors

Create a new detector by extending `BaseGovernanceDetector`:

```python
from guardian_ci.detectors import BaseGovernanceDetector

class MyCustomDetector(BaseGovernanceDetector):
    ARGUMENT = "my-custom-rule"
    HELP = "Custom governance rule"
    
    def _detect(self):
        # Implementation of detection logic
        pass
```

### Running Tests

```bash
poetry run pytest
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.