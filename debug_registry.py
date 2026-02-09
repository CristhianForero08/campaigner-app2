from campaigner_core.config.settings import settings
from campaigner_core.core.interfaces import AgentInterface
import importlib

print("Settings Loaded:", settings.agents.keys())

for name, config in settings.agents.items():
    if not config.enabled:
        print(f"Skipping {name} (Disabled)")
        continue

    print(f"\n--- Checking {name} ---")
    module_path = f"campaigner_core.agents.{name}.agent"
    try:
        module = importlib.import_module(module_path)
        print(f"Imported {module_path}")
        
        found = False
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            if isinstance(attr, type) and issubclass(attr, AgentInterface) and attr is not AgentInterface:
                print(f"  Found candidate: {attr_name}")
                print(f"    Module: {attr.__module__}")
                print(f"    Expected: {module.__name__}")
                
                if attr.__module__ == module.__name__:
                    print("    [MATCH!]")
                    found = True
                else:
                    print("    [Module mismatch (Imported?)]")
        
        if not found:
            print("  [NO VALID AGENT CLASS FOUND]")

    except Exception as e:
        print(f"  [Import Error]: {e}")
        with open("error.log", "w", encoding="utf-8") as f:
            f.write(str(e))
