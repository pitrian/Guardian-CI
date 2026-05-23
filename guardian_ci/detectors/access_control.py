"""Access control detector for Guardian-CI."""

from typing import List, Any, Dict
from slither.detectors.abstract_detector import DetectorClassification
from .governance_base import BaseGovernanceDetector


class AccessControlDetector(BaseGovernanceDetector):
    """
    Detector that checks for missing access control modifiers on public/external functions.
    """

    ARGUMENT = "access-control"
    HELP = "Detects public/external functions missing access control modifiers"
    IMPACT = DetectorClassification.HIGH
    CONFIDENCE = DetectorClassification.HIGH

    WIKI = "https://github.com/your-org/guardian-ci/wiki/AccessControlDetector"
    WIKI_TITLE = "Access Control Detector"
    WIKI_DESCRIPTION = "Checks that all public/external functions have appropriate access control modifiers"
    WIKI_EXPLOIT_SCENARIO = """
```solidity
contract Vulnerable {
    function withdraw() public {
        // Anyone can call this function to withdraw funds
        payable(msg.sender).transfer(address(this).balance);
    }
}
```
"""
    WIKI_RECOMMENDATION = "Add access control modifiers like onlyOwner or onlyRole to restrict function access"

    def __init__(self, compilation_unit: Any, **kwargs: Any) -> None:
        super().__init__(compilation_unit, **kwargs)
        # Get allowed modifiers from config, default to common access control modifiers
        self.allowed_modifiers: List[str] = self.config.get(
            "allowed_modifiers", ["onlyOwner", "onlyRole", "accessControl"]
        )

    def _detect(self) -> List[Dict]:
        """
        Detect public/external functions missing access control modifiers.

        Returns:
            List of findings in JSON format
        """
        results: List[Dict] = []

        # Iterate through all contracts
        for contract in self.compilation_unit.contracts:
            # Iterate through all functions in the contract
            for function in contract.functions:
                # Check if function is public or external
                if not (function.is_public or function.is_external):
                    continue

                # Skip view, pure, constructor, fallback, and receive functions
                if (
                    function.is_view
                    or function.is_pure
                    or function.is_constructor
                    or function.is_fallback
                    or function.is_receive
                ):
                    continue

                # Get modifier names
                modifier_names: List[str] = [
                    modifier.name for modifier in function.modifiers
                ]

                # Check if any allowed modifier is present
                has_allowed_modifier: bool = any(
                    modifier in self.allowed_modifiers for modifier in modifier_names
                )

                # If no allowed modifier found, flag as violation
                if not has_allowed_modifier:
                    description: str = (
                        f"Function '{function.name}' is missing access control modifier. "
                        f"Expected one of: {', '.join(self.allowed_modifiers)}"
                    )
                    finding: Dict = self._add_finding(
                        contract_name=contract.name,
                        function_name=function.name,
                        description=description,
                        severity=DetectorClassification.MEDIUM,  # Could be HIGH but MEDIUM to start
                    )
                    results.append(finding)

        return results
