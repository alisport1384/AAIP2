import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_budget_stop import enforce_budget

def test_budget_only_persists_at_controlled_stop():
 saved=[];assert not enforce_budget(3600,3600,40,saved.append);assert saved==[]
 with pytest.raises(TimeoutError,match='40 completed updates'):enforce_budget(3601,3600,40,saved.append)
 assert saved==[40]

def test_storage_failure_is_not_reported_as_persisted():
 def fail(_):raise OSError('storage failed')
 with pytest.raises(OSError,match='storage failed'):enforce_budget(3601,3600,40,fail)
