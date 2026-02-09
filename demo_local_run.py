import asyncio
import sys
import os

# Add root to python path to allow imports
sys.path.append(os.getcwd())

from campaigner_core.orchestrator.registry import registry
from campaigner_core.orchestrator.execution import flow_executor
from campaigner_core.config.settings import settings

async def run_demo():
    print("--- 🚀 Starting Campaigner Platform Local Demo ---")
    
    # 1. Initialize
    print("\n[1] Loading Agents from Config...")
    registry.load_agents_from_config()
    agents = registry.list_agents()
    print(f"    Active Agents: {list(agents.keys())}")

    # 2. Define Request
    campaign_id = "camp-001"
    initial_payload = {
        "product_name": "SonicAI Speaker",
        "goal": "Launch Promotion",
        "audience": "Tech Enthusiasts"
    }
    
    # 3. Define Flow
    # Flow: Copywriter generates -> Brand Guardian approves
    flow_steps = ["copywriter", "brand_guardian", "legal_compliance"]
    
    print(f"\n[2] Executing Flow: {flow_steps}")
    print(f"    Context: {initial_payload}")

    # 4. Execute
    results = await flow_executor.execute_flow(
        flow_steps=flow_steps, 
        initial_payload=initial_payload, 
        campaign_id=campaign_id
    )

    # 5. Report
    print("\n[3] Execution Results:")
    for agent, result in results.items():
        status = "✅ SUCCESS" if result.success else "❌ FAILED"
        print(f"\n    👉 {agent.upper()}: {status}")
        if result.success:
            print(f"       Outcome: {result.governance.explanation}")
            print(f"       Score: {result.governance.confidence_score}")
            if result.data.get("variants"):
                print(f"       Output: {result.data['variants'][0]}...")
    
    print("\n--- ✨ Demo Complete ---")

if __name__ == "__main__":
    asyncio.run(run_demo())
