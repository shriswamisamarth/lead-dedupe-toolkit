import sys
sys.path.insert(0, "src")
from lead_dedupe import dedupe

unique, duplicates = dedupe([
    {"name": "Asha", "email": "Asha@Example.com", "company": "Acme"},
    {"name": "Asha K", "email": "asha@example.com", "phone": "+91 90000 00000"},
    {"name": "Raj", "email": "raj@example.com", "company": "Beta"},
])
print("unique:", len(unique), "duplicates merged:", duplicates)
for lead in unique:
    print("-", lead)
