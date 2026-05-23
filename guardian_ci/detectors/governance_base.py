from typing import List, Dict, Any
from slither.detectors.abstract_detector import AbstractDetector, DetectorClassification


class BaseGovernanceDetector(AbstractDetector):
    ARGUMENT = "base-governance"
    HELP = "Base governance detector"
    IMPACT = DetectorClassification.INFORMATIONAL
    CONFIDENCE = DetectorClassification.HIGH

    WIKI = "https://github.com/your-org/guardian-ci/wiki/Detectors"
    WIKI_TITLE = "Governance Base Detector"
    WIKI_DESCRIPTION = "Base class for governance detectors"
    WIKI_EXPLOIT_SCENARIO = "N/A"
    WIKI_RECOMMENDATION = "Follow organization-specific governance rules"

    def __init__(self, compilation_unit: Any, **kwargs: Any) -> None:
        super().__init__(compilation_unit, **kwargs)
        self.config: Dict[str, Any] = kwargs.get("config", {})

    def _detect(self) -> List[Dict]:
        raise NotImplementedError("_detect must be implemented by child classes")

    def _format_result(self, info: str) -> Dict:
        return self.generate_result(info)

    def _add_finding(
        self,
        contract_name: str,
        function_name: str,
        description: str,
        severity: DetectorClassification = None,
    ) -> Dict:
        info = f"Contract {contract_name}, function {function_name}: {description}"
        return self._format_result(info)
