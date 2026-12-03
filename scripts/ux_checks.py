from dataclasses import dataclass, field
from html.parser import HTMLParser


VOID = set("area base br col embed hr img input link meta param source track wbr".split())


@dataclass(eq=False)
class Element:
    tag: str
    attrs: dict
    line: int
    parent: "Element | None"
    children: list = field(default_factory=list)

    def descendants(self):
        for child in self.children:
            yield child
            yield from child.descendants()


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Element("", {}, 0, None)
        self.stack = [self.root]
        self.feed(html)
        self.close()
        self.nodes = list(self.root.descendants())

    def handle_starttag(self, tag, attrs):
        parent = self.stack[-1]
        item = Element(tag, dict(attrs), self.getpos()[0], parent)
        parent.children.append(item)
        if tag not in VOID:
            self.stack.append(item)

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                return


def tab_panel(document):
    """Check the panel linked from the selected ARIA tab."""
    for tab in document.nodes:
        if tab.attrs.get("role") != "tab" or tab.attrs.get("aria-selected") != "true":
            continue
        panel_id = tab.attrs.get("aria-controls")
        panels = [node for node in document.nodes if panel_id and node.attrs.get("id") == panel_id]
        tab_id = tab.attrs.get("id")
        if len(panels) == 1:
            attrs = panels[0].attrs
            if attrs.get("role") == "tabpanel" and tab_id in (attrs.get("aria-labelledby") or "").split():
                continue
        yield tab.line, "Vincule la pestaña activa con un panel único que lleve su nombre."


def single_choice(document):
    """Use an explicit marker because exclusive intent cannot be inferred from HTML."""
    for group in document.nodes:
        if group.attrs.get("data-ux-choice") != "single":
            continue
        descendants = list(group.descendants())
        if group.tag == "fieldset":
            radios = [n for n in descendants if n.tag == "input" and n.attrs.get("type") == "radio"]
            names = {r.attrs.get("name") for r in radios}
            has_label = any(n.tag == "legend" for n in group.children)
            valid = bool(radios and has_label and len(names) == 1 and next(iter(names)))
            checked = sum("checked" in radio.attrs for radio in radios)
        else:
            radios = [n for n in descendants if n.attrs.get("role") == "radio"]
            has_label = group.attrs.get("aria-label") or group.attrs.get("aria-labelledby")
            valid = bool(radios and has_label and group.attrs.get("role") == "radiogroup")
            valid = valid and all(r.attrs.get("aria-checked") in {"true", "false"} for r in radios)
            checked = sum(radio.attrs.get("aria-checked") == "true" for radio in radios)
        if not valid or checked > 1:
            yield group.line, "Exponga la elección única como un grupo de radios con nombre."


def live_status(document):
    """Check explicit status markup without claiming an announcement was heard."""
    for node in document.nodes:
        if "data-ux-status" not in node.attrs:
            continue
        parent = node
        while parent:
            live = parent.attrs.get("aria-live")
            if live in {"off", "polite", "assertive"}:
                break
            if parent.attrs.get("role") in {"status", "alert", "log"}:
                break
            parent = parent.parent
        if parent is None or live == "off":
            yield node.line, "Prepare una región activa para el mensaje de estado."


CHECKS = {
    "pestana-panel": tab_panel,
    "grupo-opcion-unica": single_choice,
    "mensaje-estado": live_status,
}


def scan(html, rules):
    document = Document(html)
    for rule in rules:
        for line, message in CHECKS[rule](document):
            yield rule, line, message
