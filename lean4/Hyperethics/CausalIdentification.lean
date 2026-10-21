/-
FORM: finite Boolean countermodels of causal identification from one trace.
FRAME: reading the Boolean events as an authority's chaos, changed conditions,
access loss and later wrongdoing. This imports no hyperethics axiom, adds no
causal axiom to L4, and supplies no evidence about actual people. The hidden
trigger and other intervention remain fixed across hypothetical interventions.
The propositions concern only the defined mechanisms, not a general theorem
that every causal standard agrees about overdetermination.
-/

namespace Hyperethics.CausalIdentification

/-- Only these five event occurrences are visible in the illustrative trace.
Boolean values are dimensionless; they carry no ethical magnitude. -/
structure VisibleTrace where
  authorityAction : Bool
  authorityChaos : Bool
  contextChanged : Bool
  accessLost : Bool
  wrongdoing : Bool
  deriving DecidableEq, Repr

/-- The authority intervention drives every downstream event. -/
def authorityChain (action : Bool) : VisibleTrace :=
  ⟨action, action, action, action, action⟩

/-- A held-fixed trigger drives context, access and conduct; the authority's
action still produces chaos but is not the source of these later events. -/
def commonCause (trigger action : Bool) : VisibleTrace :=
  ⟨action, action, trigger, trigger, trigger⟩

/-- A second intervention drives context, access and conduct. -/
def competingIntervention (action other : Bool) : VisibleTrace :=
  ⟨action, action, other, other, other⟩

/-- Either intervention suffices in this one specified Boolean mechanism. -/
def redundantInterventions (action other : Bool) : VisibleTrace :=
  ⟨action, action, action || other, action || other, action || other⟩

/-- Even both natural background values have the same complete visible trace
when the authority's natural action tracks the trigger. The distinction needs
an off-natural-rule contrast or a justified structural assumption. -/
theorem allNaturalTracesAgree :
    ∀ trigger : Bool, authorityChain trigger = commonCause trigger trigger := by
  intro trigger
  rfl

/-- The factual visible trace agrees, but removing authority action while
holding the trigger fixed changes conduct in one mechanism and not the other. -/
theorem sameTraceDifferentIntervention :
    authorityChain true = commonCause true true ∧
    (authorityChain false).wrongdoing = false ∧
    (commonCause true false).wrongdoing = true := by
  decide

/-- With a competing intervention, removing authority action alone leaves
conduct; removing the other intervention does not. -/
theorem competingInterventionSeparatesRemovals :
    (competingIntervention false true).wrongdoing = true ∧
    (competingIntervention true false).wrongdoing = false := by
  decide

/-- In the redundant mechanism neither single removal changes conduct,
whereas removing both does. This fact does not choose a theory of actual cause. -/
theorem redundantInterventionsNeedJointRemoval :
    (redundantInterventions false true).wrongdoing = true ∧
    (redundantInterventions true false).wrongdoing = true ∧
    (redundantInterventions false false).wrongdoing = false := by
  decide

/-- Access loss is set by a hypothetical controlled intervention. In this
model it carries the action's effect to conduct. -/
def mediatedAccess (action accessLost : Bool) : VisibleTrace :=
  ⟨action, action, action, accessLost, accessLost⟩

/-- The same observed access loss accompanies conduct, but the conduct equation
responds directly to action rather than to the controlled access variable. -/
def directConduct (action accessLost : Bool) : VisibleTrace :=
  ⟨action, action, action, accessLost, action⟩

/-- A second route can preserve conduct when access loss is removed alone. -/
def competingAccessRoute (action accessLost other : Bool) : VisibleTrace :=
  ⟨action, action, action, accessLost, accessLost || other⟩

/-- Both natural background values leave all three five-event traces equal. -/
theorem naturalMediationTracesAgree :
    ∀ trigger : Bool,
      mediatedAccess trigger trigger = directConduct trigger trigger ∧
      directConduct trigger trigger = competingAccessRoute trigger trigger trigger := by
  intro trigger
  cases trigger <;> decide

/-- Even the total action response agrees in the first two models, while a
controlled access-restoration response separates their conduct equations. -/
theorem sameTotalDifferentMediatorResponse :
    (∀ action : Bool, mediatedAccess action action = directConduct action action) ∧
    (mediatedAccess true false).wrongdoing = false ∧
    (directConduct true false).wrongdoing = true := by
  constructor
  · intro action
    cases action <;> rfl
  · decide

/-- With the other route active, access restoration alone leaves conduct;
removing that route too changes it. This does not select an actual-cause rule. -/
theorem competingRouteMasksMediatorRestoration :
    (competingAccessRoute true false true).wrongdoing = true ∧
    (competingAccessRoute true false false).wrongdoing = false := by
  decide

/-- Two stipulated outcomes under one action and access setting. Each Boolean
is dimensionless; `capacityConstricted` is an illustrative event, not a measure
of a person's abilities or a moral magnitude. -/
structure FormativeOutcomeTrace where
  authorityAction : Bool
  accessLost : Bool
  wrongdoing : Bool
  capacityConstricted : Bool
  deriving DecidableEq, Repr

/-- Access loss mediates conduct while capacity constriction follows the action
through a different stipulated route. -/
def conductMediatedOutcome (action accessLost : Bool) : FormativeOutcomeTrace :=
  ⟨action, accessLost, accessLost, action⟩

/-- Access loss mediates capacity constriction while conduct follows the action
through a different stipulated route. -/
def formativeMediatedOutcome (action accessLost : Bool) : FormativeOutcomeTrace :=
  ⟨action, accessLost, action, accessLost⟩

/-- Natural traces and every total-action contrast agree when natural access
loss follows action. Their agreement does not identify either mediated outcome. -/
theorem naturalOutcomeTracesAgree :
    ∀ action : Bool,
      conductMediatedOutcome action action = formativeMediatedOutcome action action := by
  intro action
  cases action <;> rfl

/-- At fixed action and restored access, one model changes conduct but leaves
capacity constricted; the other changes capacity but leaves conduct. The theorem
establishes only these finite equations, not a real-world formative effect. -/
theorem sameTotalDifferentOutcomeResponse :
    (∀ action : Bool,
      conductMediatedOutcome action action = formativeMediatedOutcome action action) ∧
    (conductMediatedOutcome true false).wrongdoing = false ∧
    (conductMediatedOutcome true false).capacityConstricted = true ∧
    (formativeMediatedOutcome true false).wrongdoing = true ∧
    (formativeMediatedOutcome true false).capacityConstricted = false := by
  constructor
  · intro action
    cases action <;> rfl
  · decide

/-- Earlier access, current access and an ambiguously reported ability flag.
Every Boolean is dimensionless. The flag has no validated human meaning. -/
structure FormativeAbilityTrace where
  background : Bool
  learningAccess : Bool
  currentAccess : Bool
  capacityFlag : Bool
  deriving DecidableEq, Repr

/-- The reported ability is only a proxy for current practical access. -/
def currentAccessProxy (background learning current : Bool) : FormativeAbilityTrace :=
  ⟨background, learning, current, current⟩

/-- Earlier access builds a retained ability under stipulated standard conditions. -/
def accessLearnedAbility (background learning current : Bool) : FormativeAbilityTrace :=
  ⟨background, learning, current, learning⟩

/-- A common background factor supplies ability; access is only correlated. -/
def backgroundAbility (background learning current : Bool) : FormativeAbilityTrace :=
  ⟨background, learning, current, background⟩

/-- Both natural background values produce identical full reported traces when
earlier and current access track the background. Identity and cause are not
identified by those traces. -/
theorem naturalAbilityOpportunityTracesAgree :
    ∀ background : Bool,
      currentAccessProxy background background background =
        accessLearnedAbility background background background ∧
      accessLearnedAbility background background background =
        backgroundAbility background background background := by
  intro background
  cases background <;> decide

/-- With earlier access retained, current access withdrawal changes the proxy
but leaves the two retained-ability readings unchanged. -/
theorem currentAccessWithdrawalSeparatesProxy :
    (currentAccessProxy true true false).capacityFlag = false ∧
    (accessLearnedAbility true true false).capacityFlag = true ∧
    (backgroundAbility true true false).capacityFlag = true := by
  decide

/-- With current access retained, earlier access withdrawal changes only the
access-learned reading. These interventions are formal model operations, not
evidence of feasibility, outcome validity or human causal attribution. -/
theorem learningAccessWithdrawalSeparatesLearning :
    (currentAccessProxy true false true).capacityFlag = true ∧
    (accessLearnedAbility true false true).capacityFlag = false ∧
    (backgroundAbility true false true).capacityFlag = true := by
  decide

end Hyperethics.CausalIdentification
