"""Helpers for writing Hugo front matter safely."""


def yaml_quote(value: str) -> str:
    """Escape a string for use inside a double-quoted YAML scalar.

    Paper titles often contain LaTeX such as ``$\\Delta$``. An unescaped
    backslash (or double quote) in a double-quoted YAML string makes Hugo
    fail with "found unknown escape character", which stops the whole site
    from building.
    """
    return value.replace("\\", "\\\\").replace('"', '\\"')
