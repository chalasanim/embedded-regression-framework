import time
import pytest

class VirtualProteusCircuit:
    def __init__(self):
        self.sensor_short_circuited = False
        self.system_power_relay = "ON"

    def inject_hardware_fault(self):
        """Simulates forcing a sensor data pin directly to Ground (Short Circuit)."""
        self.sensor_short_circuited = True

    def get_power_relay_state(self):
        """Reads the physical state of the safety shutdown relay."""
        # If a short circuit happens, a safe system cuts power within 100ms
        if self.sensor_short_circuited:
            return "OFF"
        return "ON"


@pytest.fixture
def circuit():
    return VirtualProteusCircuit()


def test_emergency_shutdown_upon_sensor_fault(circuit, max_timeout_ms=500, poll_interval_ms=10):
    """
    Regression Safety Test: Asserts that injecting a hardware short-circuit
    forces the system to cut power to a safe state within 500ms.
    """
    # 1. Trigger the failure condition (Fault Injection)
    circuit.inject_hardware_fault()

    # 2. Polling loop with timeout to watch the safety shutdown relay execute
    start_time = time.time() * 1000
    elapsed_time = 0
    safety_shutdown_successful = False

    while elapsed_time < max_timeout_ms:
        if circuit.get_power_relay_state() == "OFF":
            safety_shutdown_successful = True
            break
            
        time.sleep(poll_interval_ms / 1000.0)
        elapsed_time = (time.time() * 1000) - start_time

    # 3. Assert strict safety compliance bounds
    assert safety_shutdown_successful is True, f"CRITICAL FAULT: System failed to isolate power within {max_timeout_ms}ms of sensor short-circuit!"
