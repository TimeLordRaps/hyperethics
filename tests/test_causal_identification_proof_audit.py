"""The finite causal countermodels must remain assumption-free and inventoried."""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location('causal_identification_audit',
                                                   ROOT / 'lean4/audit.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = (ROOT / 'lean4/Hyperethics/CausalIdentification.lean').read_text(encoding='utf-8')
    names = re.findall(r'(?m)^theorem (\w+)', source)
    return {f'Hyperethics.CausalIdentification.{name}': ('causal', set()) for name in names}


def test_causal_theorem_inventory_is_complete_and_axiom_free(audit):
    deps = dependencies()
    assert len(deps) == 12
    assert 'Hyperethics.CausalIdentification.allNaturalTracesAgree' in deps
    assert 'Hyperethics.CausalIdentification.naturalOutcomeTracesAgree' in deps
    assert 'Hyperethics.CausalIdentification.sameTotalDifferentOutcomeResponse' in deps
    assert 'Hyperethics.CausalIdentification.naturalAbilityOpportunityTracesAgree' in deps
    assert 'Hyperethics.CausalIdentification.currentAccessWithdrawalSeparatesProxy' in deps
    assert 'Hyperethics.CausalIdentification.learningAccessWithdrawalSeparatesLearning' in deps
    audit.check_causal_dependencies(deps)


@pytest.mark.parametrize('mutation', ('missing', 'wrong_kind', 'hidden_axiom', 'extra'))
def test_causal_audit_rejects_inventory_or_assumption_mutation(audit, mutation):
    deps = dependencies()
    name = 'Hyperethics.CausalIdentification.sameTraceDifferentIntervention'
    if mutation == 'missing':
        deps.pop(name)
    elif mutation == 'wrong_kind':
        deps[name] = ('transition', set())
    elif mutation == 'hidden_axiom':
        deps[name] = ('causal', {'Hyperethics.Consent.axOperationIsMinded'})
    else:
        deps['Hyperethics.CausalIdentification.unreported'] = ('causal', set())
    with pytest.raises(audit.AuditFailure, match='causal'):
        audit.check_causal_dependencies(deps)


@pytest.mark.parametrize('name', (
    'naturalMediationTracesAgree', 'sameTotalDifferentMediatorResponse',
    'competingRouteMasksMediatorRestoration',
    'naturalOutcomeTracesAgree', 'sameTotalDifferentOutcomeResponse',
    'naturalAbilityOpportunityTracesAgree',
    'currentAccessWithdrawalSeparatesProxy',
    'learningAccessWithdrawalSeparatesLearning',
))
def test_mediation_countermodels_remain_in_kernel_inventory(audit, name):
    deps = dependencies()
    deps.pop(f'Hyperethics.CausalIdentification.{name}')
    with pytest.raises(audit.AuditFailure, match='causal'):
        audit.check_causal_dependencies(deps)
