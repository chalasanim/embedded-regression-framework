import time
import pytest

class VirtualProteusHardware:
    def __init__(self):
        # Count loops instead of system clock time to ensure 100% stability in cloud runners
        self.query_count = 0

    def get_valve_pin_state(self):
        self.query_count += 1
        # Simulate the hardware register changing state on the 4th polling request
        if self.query_count >= 4:
            return "HIGH"
        return "LOW"


@pytest.fixture
def hardware():
    """Pytest fixture to handle virtual hardware setup and teardown."""
    hw = VirtualProteusHardware()
    yield hw
    del hw


def test_valve_opening_regression(hardware, max_timeout_ms=2000, poll_interval_ms=50):
    """Regression test: Verifies valve opens within the 2000ms safety threshold."""
    start_time = time.time() * 1000
    elapsed_time = 0
    test_passed = False

    while elapsed_time < max_timeout_ms:
        # Querying the virtual hardware state
        if hardware.get_valve_pin_state() == "HIGH":
            test_passed = True
            break
            
        time.sleep(poll_interval_ms / 1000.0)
        elapsed_time = (time.time() * 1000) - start_time

    # Assert statement triggers Pytest pass/fail mechanics
    assert test_passed is True, f"Valve failed to open within safety limit of {max_timeout_ms}ms"
