"""Tests for front matter escaping."""

import pytest

from frontmatter import yaml_quote


def test_escapes_backslash_from_latex():
    assert yaml_quote(r"On-the-fly $\Delta$-ML") == r"On-the-fly $\\Delta$-ML"


def test_escapes_double_quotes():
    assert yaml_quote('The "best" model') == r'The \"best\" model'


def test_plain_text_unchanged():
    assert yaml_quote("Today: Foo and more.") == "Today: Foo and more."


@pytest.mark.parametrize(
    "value",
    [
        r"Today: $\mathcal{H}_\infty$ Grid-Forming Control and more.",
        r'A "quoted" title with C:\path and $\Delta$',
    ],
)
def test_round_trips_through_yaml(value):
    yaml = pytest.importorskip("yaml")
    parsed = yaml.safe_load(f'description: "{yaml_quote(value)}"')
    assert parsed["description"] == value
