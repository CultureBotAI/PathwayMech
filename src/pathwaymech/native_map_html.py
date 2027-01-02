"""Parse the native map HTML with the browser's text and element boundaries."""


def parse_map_html(source: bytes, context: str):
    from html5lib import HTMLParser

    parser = HTMLParser(namespaceHTMLElements=False)
    document = parser.parse(source.decode("utf-8"))
    for _, error, details in parser.errors:
        # The tree already discarded repeated attributes, including id and type.
        if error == "duplicate-attribute":
            raise ValueError(f"Duplicate HTML attribute in {context}")
        if error == "expected-named-closing-tag-but-got-eof" and details.get("name") == "script":
            raise ValueError(f"Unclosed script in {context}")
    # HTML5 repairs an unfinished document. Inspect the open elements at EOF
    # before using the repaired tree. A label need not have a "for" attribute.
    stack = parser.tree.openElements
    for node in reversed(stack):
        if node.name == "option":
            control = next((el for el in reversed(stack) if el.name == "select"), None)
            name = control.attributes.get("id") if control is not None else None
            raise ValueError(f"Unclosed native map option in {name or 'unnamed control'}")
        if node.name == "select":
            name = node.attributes.get("id") or "unnamed control"
            raise ValueError(f"Unclosed native map select {name}")
        if node.name == "label":
            name = node.attributes.get("for") or "unnamed control"
            raise ValueError(f"Unclosed native map label for {name}")
    return document
