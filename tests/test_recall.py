import pytest
import mobile.recall as mod

CASES = [
    ("rcl_broadcast", (1,)),
    ("rcl_new_msg_id", (1,)),
    ("rcl_digest_remove", (1,)),
    ("rcl_event_order", (1,)),
    ("rcl_cache_invalidate", (1,)),
    ("rcl_server_confirm", (1,)),
    ("load_recall", (1,)),
    ("build_recall", (1,)),
    ("render_recall", (1,)),
    ("validate_recall", (1,)),
    ("metrics_recall", (1,)),
    ("audit_recall", (1,)),
    ("fallback_recall", (1,)),
    ("determinism_recall", (1,)),
    ("replay_recall", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
