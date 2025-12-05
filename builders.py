from typing import Any, Dict, List, Optional

class EncodingBuilder:
    def __init__(self) -> None:
        # Will store something like {"x": "foo", "y": "bar"}.
        self._values: Dict[str, str] = {}
        # Used in the channel() -> field() pattern.
        self._current_channel: Optional[str] = None

    def channel(self, name: str) -> "EncodingBuilder":
        # Only allow channels that the schema knows about.
        if name not in ("x", "y", "color"):
            raise ValueError(f"Invalid channel '{name}'. Expected 'x', 'y', or 'color'.")
        self._current_channel = name
        return self

    def field(self, field_name: str) -> "EncodingBuilder":
        # The user is supposed to call channel() before field()
        if self._current_channel is None:
            raise RuntimeError(
                "field() called without channel(). "
                "Call channel('x'|'y'|'color') first."
            )
        self._values[self._current_channel] = field_name
        return self

    # Convenience helpers.
    def x(self, field_name: str) -> "EncodingBuilder":
        return self.channel("x").field(field_name)

    def y(self, field_name: str) -> "EncodingBuilder":
        return self.channel("y").field(field_name)

    def color(self, field_name: str) -> "EncodingBuilder":
        return self.channel("color").field(field_name)

    def to_dict(self) -> Dict[str, str]:
        # Return the encoding object in the shape required by the JSON schema
        return dict(self._values)


class VisualizationBuilder:
    """
    Builder for a 'visualization' node. This holds a mark and an encoding.

    Example:
        v = (visualization()
             .mark("bar")
             .add_encoding(encoding().x("category").y("value"))
        )
        spec = v.to_dict()
    """

    def __init__(self) -> None:
        self._mark: Optional[str] = None
        self._encoding: Optional[EncodingBuilder] = None

    def mark(self, mark_type: str) -> "VisualizationBuilder":
        allowed = {"bar", "line", "point", "area"}
        if mark_type not in allowed:
            raise ValueError(
                f"Invalid mark '{mark_type}'. Must be one of: {sorted(allowed)}"
            )
        self._mark = mark_type
        return self

    def add_encoding(self, enc: EncodingBuilder) -> "VisualizationBuilder":
        self._encoding = enc
        return self

    def to_dict(self) -> Dict[str, Any]:
        if self._mark is None:
            raise RuntimeError("mark() must be called before to_dict().")
        if self._encoding is None:
            raise RuntimeError("add_encoding() must be called before to_dict().")

        return {
            "type": "visualization",
            "mark": self._mark,
            "encoding": self._encoding.to_dict(),
        }


class LayoutBuilder:
    """
    Builder for a 'layout' node, which contains child visualizations or layouts.

    Example:
        L = (layout()
             .direction("vertical")
             .gap("16px")
             .add_child(visualization().mark("bar").add_encoding(...))
        )
    """

    def __init__(self) -> None:
        self._direction: Optional[str] = None
        self._gap: Optional[str] = None
        self._children: List[Any] = []

    def direction(self, direction: str) -> "LayoutBuilder":
        allowed = {"vertical", "horizontal"}
        if direction not in allowed:
            raise ValueError(
                f"Invalid direction '{direction}'. Allowed: {sorted(allowed)}"
            )
        self._direction = direction
        return self

    def gap(self, gap_value: str) -> "LayoutBuilder":
        self._gap = gap_value
        return self

    def add_child(self, child: Any) -> "LayoutBuilder":
        self._children.append(child)
        return self

    def to_dict(self) -> Dict[str, Any]:
        if self._direction is None:
            raise RuntimeError("direction() must be set before to_dict().")
        if self._gap is None:
            raise RuntimeError("gap() must be set before to_dict().")
        if not self._children:
            raise RuntimeError("Layout must have at least one child.")

        return {
            "type": "layout",
            "direction": self._direction,
            "gap": self._gap,
            "children": [child.to_dict() for child in self._children],
        }


def encoding() -> EncodingBuilder:
    return EncodingBuilder()


def visualization() -> VisualizationBuilder:
    return VisualizationBuilder()


def layout() -> LayoutBuilder:
    return LayoutBuilder()