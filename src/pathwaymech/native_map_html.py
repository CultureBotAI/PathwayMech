"""Parse the native map HTML with the browser's text and element boundaries."""

from html5lib import HTMLParser


def parse_map_html(source: bytes, context: str):
    parser = HTMLParser(namespaceHTMLElements=False)
    document = parser.parse(source.decode("utf-8"))
    for _, error, details in parser.errors:
        # The tree already discarded repeated attributes, including id and type.
        if error == "duplicate-attribute":
            raise ValueError(f"Duplicate HTML attribute in {context}")
        if error == "expected-named-closing-tag-but-got-eof" and details.get("name") == "script":
            raise ValueError(f"Unclosed script in {context}")
    return document
