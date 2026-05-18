import time

def test_valve_opening_regression(get_valve_state_func, expected_state="OPEN", max_timeout_ms=2000, poll_interval_ms=50):
    """
    Polls the virtual hardware state until it matches expected_state 
    or hits the max_timeout_ms.
    """
    start_time = time.time() * 1000  # Convert to milliseconds
    elapsed_time = 0

    while elapsed_time < max_timeout_ms:
        # Fetch the current state from Proteus VSM API / Mock API
        current_state = get_valve_state_func()
        
        if current_state == expected_state:
            print(f"✅ Test Passed! State reached '{expected_state}' in {elapsed_time:.0f}ms.")
            return True
            
        time.sleep(poll_interval_ms / 1000.0)  # Convert interval to seconds
        elapsed_time = (time.time() * 1000) - start_time

    print(f"❌ Test Failed! State did not reach '{expected_state}' within {max_timeout_ms}ms.")
    return False

# --- Quick Test Demonstration ---
# Mocking a valve that opens unexpectedly fast at 150ms
mock_start = time.time()
def mock_proteus_valve_api():
    return "OPEN" if (time.time() - mock_start) > 0.150 else "CLOSED"

# This will exit early around 150ms-200ms instead of waiting the full 2000ms!
test_valve_opening_regression(mock_proteus_valve_api)
