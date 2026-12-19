from html.parser import HTMLParser
from pathlib import Path


class DocumentParser(HTMLParser):
    pass


def test_html_documents_parse():
    paths = list(Path(".").glob("*.html")) + list(Path("weekly_updates").glob("*.html"))
    assert paths
    for path in paths:
        parser = DocumentParser()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
