"""Tests for AccessControlDetector."""

import pytest
from slither import Slither
from guardian_ci.detectors.access_control import AccessControlDetector


# Test contract with proper access control
SECURE_CONTRACT = """
pragma solidity ^0.8.0;

import "@openzeppelin/contracts/access/Ownable.sol";

contract SecureContract is Ownable {
    function withdraw() public onlyOwner {
        payable(msg.sender).transfer(address(this).balance);
    }
    
    function deposit() public payable {
        // No modifier needed for deposit
    }
}
"""

# Test contract missing access control
VULNERABLE_CONTRACT = """
pragma solidity ^0.8.0;

contract VulnerableContract {
    function withdraw() public {
        payable(msg.sender).transfer(address(this).balance);
    }
    
    function deposit() public payable {
        // No modifier needed for deposit
    }
}
"""


def test_access_control_detector_secure_contract():
    """Test that secure contract passes the access control check."""
    # Create temporary contract file
    with open("SecureContract.sol", "w") as f:
        f.write(SECURE_CONTRACT)

    try:
        # Run Slither analysis
        slither = Slither("SecureContract.sol")

        # Run our detector
        detector = AccessControlDetector(slither)
        results = detector._detect()

        # Should have no findings for secure contract
        assert len(results) == 0

    finally:
        # Clean up
        import os

        if os.path.exists("SecureContract.sol"):
            os.remove("SecureContract.sol")


def test_access_control_detector_vulnerable_contract():
    """Test that vulnerable contract fails the access control check."""
    # Create temporary contract file
    with open("VulnerableContract.sol", "w") as f:
        f.write(VULNERABLE_CONTRACT)

    try:
        # Run Slither analysis
        slither = Slither("VulnerableContract.sol")

        # Run our detector
        detector = AccessControlDetector(slither)
        results = detector._detect()

        # Should have findings for vulnerable contract
        assert len(results) > 0

        # Check that we found the withdraw function
        withdraw_found = any("withdraw" in result.get("info", "") for result in results)
        assert withdraw_found, (
            "Should detect missing access control on withdraw function"
        )

    finally:
        # Clean up
        import os

        if os.path.exists("VulnerableContract.sol"):
            os.remove("VulnerableContract.sol")


def test_access_control_detector_with_custom_modifiers():
    """Test detector with custom allowed modifiers."""
    # Contract using a custom modifier
    CUSTOM_CONTRACT = """
    pragma solidity ^0.8.0;

    contract CustomContract {
        modifier onlyAdmin() {
            require(msg.sender == admin, "Not admin");
            _;
        }
        
        address public admin;
        
        constructor() {
            admin = msg.sender;
        }
        
        function withdraw() public onlyAdmin {
            payable(msg.sender).transfer(address(this).balance);
        }
    }
    """

    # Create temporary contract file
    with open("CustomContract.sol", "w") as f:
        f.write(CUSTOM_CONTRACT)

    try:
        # Run Slither analysis
        slither = Slither("CustomContract.sol")

        # Run detector with custom allowed modifiers
        detector = AccessControlDetector(
            slither, config={"allowed_modifiers": ["onlyAdmin"]}
        )
        results = detector._detect()

        # Should have no findings since onlyAdmin is allowed
        assert len(results) == 0

    finally:
        # Clean up
        import os

        if os.path.exists("CustomContract.sol"):
            os.remove("CustomContract.sol")
