"""FRAME: one bounded, observed formative capability event.

This application outcome is a stipulated ability under named conditions. It is
not Layer 4's capacity to rescind, general agency, actual opportunity, moral
worth or a whole-life measure. The Boolean presence flag has no physical unit
or magnitude. The locator names a source without authenticating it.
"""

from dataclasses import dataclass

from .formation import History, _position
from .ground import _name


@dataclass(frozen=True, slots=True)
class FormativeCapacityObservation:
    """Presence of one defined ability after the history's recorded episodes."""

    history: History
    key: str
    definition: str
    conditions: str
    position: int
    present: bool
    locator: str

    def __post_init__(self) -> None:
        if type(self.history) is not History:
            raise TypeError("capacity observation needs an exact History")
        for name in ("key", "definition", "conditions", "locator"):
            _name(getattr(self, name), name)
        _position(self.position)
        if any(episode.position >= self.position for episode in self.history.episodes):
            raise ValueError("capacity observation must follow the formative episodes")
        if type(self.present) is not bool:
            raise TypeError("capacity presence must be Boolean")
