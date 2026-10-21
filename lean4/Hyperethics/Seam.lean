/-
Hyperethics.Seam
The seam between L1 and L2: that an entity has a will at all.

Source: `L2_will.hm`, Section I (`opaque will-of`), and GC-3.

THIS MODULE DECLARES ONE ASSUMPTION AND PROVES NOTHING. The emptiness is the
content. `L2_will.hm` records GC-3 as NOT DISCHARGED -- that a bearer HAS a will
is an ADDITION to the layers below, not a consequence of them -- and this file is
what that looks like once it is mechanized. There is a declaration connecting the
layers, and there is nothing derived across it.

WHAT THE 2026-09-21 RENUMBERING CHANGED, AND WHAT IT DID NOT. Before it, entity
was L2 and will was L1, so the seam ran from L0 straight to the will layer and
was typed `Realm -> Will`, total on realms. `L2_entity.hm` recorded that with a
class in hand the honest signature narrows the domain to entities, and recorded
equally that THE NARROWING WAS DELIBERATELY NOT APPLIED, because narrowing a
lower layer from above would have made that layer's own graduation accounting
describe a layer that no longer existed.

That objection is void under the new order: entity is BELOW will, so the
narrowing is not a reach downward but the signature the ordering supplies. IT IS
APPLIED HERE. The second reason the old file gave still stands and is the reason
this discharges nothing: `normEntity` is opaque, so narrowing an assumed map to a
class whose membership is unsettled RELOCATES the assumption rather than retiring
it. What changed is where the assumption sits, not whether it is one.

The audit checks the stronger form of the same fact: that
`Hyperethics.Seam.willOf` appears in the axiom dependencies of NO declaration in
this translation. A future layer that closes the seam will make it appear, and
the audit will say so rather than the reader having to notice.

WHAT THIS DOES NOT SAY. It does not say the seam is unclosable, or that a will
cannot be derived from a creation ground. It says that the four axioms of
`L0_creation.hm` and the four of `L1_entity.hm` do not derive one, and that this
translation assumes rather than argues the connection.
-/

import Hyperethics.L1Entity

namespace Hyperethics
namespace Seam

/-- `will-of x h`: the will borne by entity x.

OPEN (GC-3). This is the seam, and it is not free. Neither L0's axioms nor L1's
mention a will, so nothing derives this map; it is assumed.

NARROWED TO ENTITIES, which the 2026-09-21 renumbering licenses and which is not
a discharge. The domain is now `Borne (Entity.normEntity x)` rather than all of `Realm`,
so the map says less than it did. It still says the one thing GC-3 is about, and
`Entity.normEntity` being opaque is why saying less is not the same as assuming
less.

IT IS NOT `Carrier.willRepresentationOf`. That map yields the Will that
REPRESENTS x and is total on its domain by `axEntityIsWillRepresentable`; this
one yields the Will x BEARS and is warranted by nothing. Nothing in this
translation connects them, which is L1's GC-8. -/
axiom willOf : ∀ x : Realm, Borne (Entity.normEntity x) → Carrier.Will

end Seam
end Hyperethics
