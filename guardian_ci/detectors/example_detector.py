"""Example governance detector for Guardian-CI."""

from typing import List
from slither.detectors.abstract_detector import DetectorClassification
from guardian_ci.detectors.governance_base import BaseGovernanceDetector


class ExampleGovernanceDetector(BaseGovernanceDetector):
    """
    Example detector that demonstrates the governance detector framework.

    This detector is for demonstration purposes only.
    """

    ARGUMENT = "example-governance"
    HELP = "Example governance rule detector"
    IMPACT = DetectorClassification.MEDIUM
    CONFIDENCE = DetectorClassification.HIGH

    WIKI = "https://github.com/your-org/guardian-ci/wiki/ExampleDetector"
    WIKI_TITLE = "Example Governance Detector"
    WIKI_DESCRIPTION = "Example detector for demonstration purposes"
    WIKI_EXPLOIT_SCENARIO = """
```solidity
contract ExampleContract {
    function dangerousFunction() public {
        // This function violates the example governance rule
    }
}
```
"""
    WIKI_RECOMMENDATION = "Follow the organization's governance guidelines"

    def _detect(self) -> List[dict]:
        """
        Example detection logic.

        In a real implementation, this would analyze the contract
        and return findings where governance rules are violated.

        Returns:
            List of findings in JSON format
        """
        results = []

        # This is a placeholder implementation
        # In practice, you would iterate through contracts and functions
        # to check for governance violations

        for contract in self.compilation_unit.contracts:
            # Example check: Ensure contract has a specific modifier
            # This is just an example and would need actual implementation
            info = f"Example governance check for contract {contract.name}"
            result = self._format_result(info)
            results.append(result)

        return results
