/-
Hyperethics.Carrier
The Will type, and nothing else.

Source: `L2_will.hm`, Section I (`primitive Will :: Type`).

THIS MODULE EXISTS BECAUSE OF THE 2026-09-21 RENUMBERING. Entity is now L1 and
will is L2, so the entity layer is stated BELOW the will layer and still has to
name the type a will IS: `will-representation-of` returns one. A type cannot be
imported from above, so the carrier is separated from both layers that use it.

WHAT IT IS AND IS NOT. It is the type, alone. It carries no components, no
axiom, no relation to the six components L2 enumerates, and no claim that any
object HAS one. The structure of a will is `Hyperethics.Will` in
`Hyperethics.L2Will`, which assumes less by enumerating rather than declaring;
that anything bears one is `Hyperethics.Seam`, which assumes more.

Splitting the type out of the seam MADE THE SEAM SMALLER, and that is the only
thing the split establishes. Before the renumbering `Hyperethics.Seam` declared
two axioms, the type and the map. It now declares one. The map is what GC-3 is
about and it is untouched.
-/

namespace Hyperethics
namespace Carrier

/-- The will tensor as an object: the thing a bearer's will IS.

The source declares `primitive Will :: Type` with six components. The COMPONENTS
are enumerated and so are defined concretely in `Hyperethics.L2Will`, which
assumes less than declaring them opaque. The TENSOR itself is not enumerated, so
it stays an assumption here.

Nothing constrains it. It has no fields, no axioms, and no relation to the six
components -- the translation does not claim that this type is built from them,
because the source does not establish that either. -/
axiom Will : Type

end Carrier
end Hyperethics
