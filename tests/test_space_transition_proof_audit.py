"""A proposed successor interface must expose every axiom dependency."""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location('space_transition_audit', ROOT / 'lean4/audit.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = (ROOT / 'lean4/Hyperethics/SpaceTransition.lean').read_text(encoding='utf-8')
    names = re.findall(r'(?m)^theorem (\w+)', source)
    return {f'Hyperethics.SpaceTransition.{name}': ('transition', set()) for name in names}


def test_transition_result_inventory_is_complete_and_axiom_free(audit):
    deps = dependencies()
    assert len(deps) == 2
    audit.check_transition_dependencies(deps)


@pytest.mark.parametrize('mutation', ('missing', 'wrong_kind', 'hidden_axiom', 'extra'))
def test_transition_result_audit_rejects_mutations(audit, mutation):
    deps = dependencies()
    name = 'Hyperethics.SpaceTransition.sameFragmentDifferentSuccessor'
    if mutation == 'missing':
        deps.pop(name)
    elif mutation == 'wrong_kind':
        deps[name] = ('measure', set())
    elif mutation == 'hidden_axiom':
        deps[name] = ('transition', {'Hyperethics.Consent.axOperationIsMinded'})
    else:
        deps['Hyperethics.SpaceTransition.unreported'] = ('transition', set())
    with pytest.raises(audit.AuditFailure, match='transition'):
        audit.check_transition_dependencies(deps)
