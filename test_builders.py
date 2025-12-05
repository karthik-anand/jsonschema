import json
import os
import unittest

from builders import encoding, visualization, layout


HERE = os.path.dirname(__file__)


def load_json(filename: str):
    path = os.path.join(HERE, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


class VisualizationBuilderTests(unittest.TestCase):
    def test_example1_matches_json(self):
        expected = load_json("example.json")

        built = (
            visualization()
            .mark("bar")
            .add_encoding(
                encoding()
                .x("a")
                .y("b")
                .color("c")
            )
            .to_dict()
        )

        self.assertEqual(built, expected)

    def test_example2_matches_json(self):
        expected = load_json("example2.json")

        inner = (
            layout()
            .direction("horizontal")
            .gap("8px")
            .add_child(
                visualization()
                .mark("point")
                .add_encoding(
                    encoding()
                    .x("d")
                    .y("e")
                    .color("f")
                )
            )
            .add_child(
                visualization()
                .mark("area")
                .add_encoding(
                    encoding()
                    .x("g")
                    .y("h")
                    .color("i")
                )
            )
        )

        built = (
            layout()
            .direction("vertical")
            .gap("16px")
            .add_child(
                visualization()
                .mark("line")
                .add_encoding(
                    encoding()
                    .x("a")
                    .y("b")
                    .color("c")
                )
            )
            .add_child(inner)
            .to_dict()
        )

        self.assertEqual(built, expected)


if __name__ == "__main__":
    unittest.main()