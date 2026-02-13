import sys
import os

sys.path.append(os.getcwd())

try:
    from campaigner_core.infra.persistence import repo
    print("Listing campaigns...")
    campaigns = repo.list_all()
    print(f"Found {len(campaigns)} campaigns")
except Exception as e:
    print(f"Error accessing DB: {e}")
    import traceback
    traceback.print_exc()
