def generate_test_scenarios(requirement):
    return f"""
Positive Test Cases:
1. Verify the system satisfies: {requirement}
2. Verify expected output is generated.
3. Verify valid inputs are accepted.

Negative Test Cases:
1. Verify invalid inputs are rejected.
2. Verify system handles errors gracefully.
3. Verify unexpected conditions do not crash the system.
"""

def generate_bdd(requirement):
    return f"""
Feature: Requirement Validation

Scenario: Execute requirement

Given the system is operational
When the user performs the required action
Then the system should satisfy:
{requirement}
"""