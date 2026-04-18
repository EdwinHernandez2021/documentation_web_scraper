# `html.entities` â Definitions of HTML general entities[Â¶](#module-html.entities "Link to this heading")

**Source code:** [Lib/html/entities.py](https://github.com/python/cpython/tree/3.14/Lib/html/entities.py)

---

This module defines four dictionaries, [`html5`](#html.entities.html5 "html.entities.html5"),
[`name2codepoint`](#html.entities.name2codepoint "html.entities.name2codepoint"), [`codepoint2name`](#html.entities.codepoint2name "html.entities.codepoint2name"), and [`entitydefs`](#html.entities.entitydefs "html.entities.entitydefs").

html.entities.html5[Â¶](#html.entities.html5 "Link to this definition")
:   A dictionary that maps HTML5 named character references [[1]](#id2) to the
    equivalent Unicode character(s), e.g. `html5['gt;'] == '>'`.
    Note that the trailing semicolon is included in the name (e.g. `'gt;'`),
    however some of the names are accepted by the standard even without the
    semicolon: in this case the name is present with and without the `';'`.
    See also [`html.unescape()`](html.html#html.unescape "html.unescape").

    Added in version 3.3.

html.entities.entitydefs[Â¶](#html.entities.entitydefs "Link to this definition")
:   A dictionary mapping XHTML 1.0 entity definitions to their replacement text in
    ISO Latin-1.

html.entities.name2codepoint[Â¶](#html.entities.name2codepoint "Link to this definition")
:   A dictionary that maps HTML4 entity names to the Unicode code points.

html.entities.codepoint2name[Â¶](#html.entities.codepoint2name "Link to this definition")
:   A dictionary that maps Unicode code points to HTML4 entity names.

Footnotes

[[1](#id1)]

See <https://html.spec.whatwg.org/multipage/named-characters.html#named-character-references>