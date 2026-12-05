from aaip2_prompt_factor_spec import CELLS,tool_schemas,without_descriptions,system_text
from aaip2_foundation_spec import items

def test_only_descriptions_differ():
 assert without_descriptions(tool_schemas(False))==without_descriptions(tool_schemas(True))
 assert tool_schemas(False)!=tool_schemas(True)
 assert all(x['function']['name']!='kb_commit_discovery' for x in tool_schemas(True))
def test_inventory_and_factors():
 assert len(CELLS)==4 and len(set((a,b) for _,a,b in CELLS))==4
 assert len(items())==60 and sum(x['language']=='fa' for x in items())==30
 assert system_text(True).startswith(system_text(False))
