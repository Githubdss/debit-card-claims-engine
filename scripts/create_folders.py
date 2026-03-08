import os

structure = [
    "claims-agent/app/models",
    "claims-agent/app/services",
    "claims-agent/app/tools",
    "claims-agent/app/agents",
    "claims-agent/app/workflows",
    "claims-agent/app/network",
    "claims-agent/ui",
    "claims-agent/config/visa",
    "claims-agent/config/mastercard",
    "claims-agent/tests",
    "claims-agent/data",
    "claims-agent/docs",
]

files = {
    "claims-agent/app/main.py": "",
    "claims-agent/app/models/claim.py": "",
    "claims-agent/app/models/transaction.py": "",
    "claims-agent/app/models/customer.py": "",
    "claims-agent/app/models/evidence.py": "",
    "claims-agent/app/services/core_api_mock.py": "",
    "claims-agent/app/services/fraud_api_mock.py": "",
    "claims-agent/app/services/rules_engine.py": "",
    "claims-agent/app/services/rag_engine.py": "",
    "claims-agent/app/services/audit_log.py": "",
    "claims-agent/app/tools/transaction_tools.py": "",
    "claims-agent/app/tools/fraud_tools.py": "",
    "claims-agent/app/tools/rules_tools.py": "",
    "claims-agent/app/agents/claims_agent.py": "",
    "claims-agent/app/workflows/transaction_validation.py": "",
    "claims-agent/app/workflows/fraud_evaluation.py": "",
    "claims-agent/app/workflows/provisional_credit.py": "",
    "claims-agent/app/workflows/visa_vrol.py": "",
    "claims-agent/app/workflows/mc_drs.py": "",
    "claims-agent/app/workflows/claims_pipeline.py": "",
    "claims-agent/app/network/router.py": "",
    "claims-agent/ui/examiner_app.py": "",
    "claims-agent/tests/test_rules_engine.py": "",
    "claims-agent/tests/test_transaction_lookup.py": "",
    "claims-agent/tests/test_network_router.py": "",
    "claims-agent/requirements.txt": "",
}

# Create folders
for folder in structure:
    os.makedirs(folder, exist_ok=True)

# Create files
for filepath, content in files.items():
    with open(filepath, "w") as f:
        f.write(content)

print("Project structure created successfully!")