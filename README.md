# Automated Hardware-in-the-Loop (HIL) Regression Test Framework

An automated, enterprise-grade regression testing suite built with **Python** and **Pytest**. This framework is engineered to validate embedded hardware firmware states in real-time simulations, replacing brittle, hardcoded execution delays with dynamic asynchronous polling hooks.

## 🎯 Target Skill Set (Cambridge Tech Market Realignment)
* **Testing Domain**: System Testing, Regression Testing, Boundary and Fault-Injection Testing.
* **Automation Engineering**: Pytest Framework Architecture, Resource Fixturing, and Setup/Teardown lifecycles.
* **Embedded System Paradigms**: Software-in-the-Loop (SIL) validation, Hardware-in-the-Loop (HIL) interfaces, API Mocking.
* **Infrastructure**: Git Version Control, Continuous Integration (CI) readiness.

## 📂 Repository Structure
```text
embedded-regression-framework/
├── .github/workflows/
│   └── ci.yml          # Continuous Integration automated test pipeline
├── tests/
│   ├── __init__.py     # Package initialization for test modules
│   └── test_valves.py  # Asynchronous regression test execution suites
├── simulation/
│   └── project.pdsprj  # Dedicated space for Proteus VSM simulation blueprints
├── requirements.txt    # Frozen Python core framework dependencies
└── README.md           # Production-grade technical architecture documentation
```

## ⚙️ Core Engineering Design: Solving Test Flakiness
A common anti-pattern in hardware regression testing is using static `time.sleep()` statements to handle variable system latency (e.g., waiting for an I2C relay to fire or an MQTT valve to transit states). In a massive nightly pipeline, this introduces severe performance bottlenecks and "flaky" results.

This framework implements a **Deterministic Asynchronous Polling Loop with a Timeout Fallback**:
1. **Dynamic Frequency**: Queries the target virtual register / hardware hardware API at micro-windows (default: 50ms).
2. **Early Termination**: Drops out of the test runner immediately upon boundary validation, returning time resources to the pipeline.
3. **Strict Assertion Boundaries**: Triggers an explicit test failure if execution boundaries transcend safety thresholds (default: 2000ms).

## 🚀 Getting Started

### Prerequisites
* Python 3.10 or higher installed.

### Installation
Clone the production branch and install the system dependencies:
```bash
git clone https://github.com
cd embedded-regression-framework
pip install -r requirements.txt
```

### Running the Regression Suite
To execute the automated regression test with full log verbosity, run:
```bash
pytest -v -s
```
