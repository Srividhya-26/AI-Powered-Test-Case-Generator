from nlp_module import extract_requirements
from genai_module import generate_test_scenarios, generate_bdd
from report_generator import generate_csv, generate_pdf

def main():
    requirement = input("Enter requirement: ")

    extracted = extract_requirements(requirement)
    print("\n🔹 Extracted Requirement Details:")
    for k, v in extracted.items():
        print(f"{k.title()}: {v}")

    print("\n🟣 Generating Scenarios and Test Cases...\n")
    scenarios = generate_test_scenarios(requirement)
    print(scenarios)

    print("\n🟣 Generating BDD Scenario...\n")
    bdd = generate_bdd(requirement)
    print(bdd)

    data = [{
        "requirement": requirement,
        "actor": extracted["actor"],
        "action": extracted["action"],
        "condition": extracted["condition"],
        "outcome": extracted["outcome"],
        "bdd": bdd,
        "scenarios": scenarios
    }]
    generate_csv(data)
    generate_pdf(data)

if __name__ == "__main__":
    main()
