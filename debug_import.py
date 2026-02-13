import sys
import os
sys.path.append(os.path.abspath(os.getcwd()))

try:
    import campaigner_core.core.domain as domain
    print("Domain module file:", domain.__file__)
    print("Attributes in domain:", dir(domain))
    from campaigner_core.core.domain import CampaignType
    print("Successfully imported CampaignType")
except Exception as e:
    print("Error:", e)
