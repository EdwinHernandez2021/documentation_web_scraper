# `token` â Constants used with Python parse trees[Â¶](#module-token "Link to this heading")

**Source code:** [Lib/token.py](https://github.com/python/cpython/tree/3.14/Lib/token.py)

---

This module provides constants which represent the numeric values of leaf nodes
of the parse tree (terminal tokens). Refer to the file `Grammar/Tokens`
in the Python distribution for the definitions of the names in the context of
the language grammar. The specific numeric values which the names map to may
change between Python versions.

The module also provides a mapping from numeric codes to names and some
functions. The functions mirror definitions in the Python C header files.

Note that a tokenâs value may depend on tokenizer options. For example, a
`"+"` token may be reported as either [`PLUS`](#token.PLUS "token.PLUS") or [`OP`](#token.OP "token.OP"), or
a `"match"` token may be either [`NAME`](#token.NAME "token.NAME") or [`SOFT_KEYWORD`](#token.SOFT_KEYWORD "token.SOFT_KEYWORD").

token.tok\_name[Â¶](#token.tok_name "Link to this definition")
:   Dictionary mapping the numeric values of the constants defined in this module
    back to name strings, allowing more human-readable representation of parse trees
    to be generated.

token.ISTERMINAL(*x*)[Â¶](#token.ISTERMINAL "Link to this definition")
:   Return `True` for terminal token values.

token.ISNONTERMINAL(*x*)[Â¶](#token.ISNONTERMINAL "Link to this definition")
:   Return `True` for non-terminal token values.

token.ISEOF(*x*)[Â¶](#token.ISEOF "Link to this definition")
:   Return `True` if *x* is the marker indicating the end of input.

The token constants are:

token.NAME[Â¶](#token.NAME "Link to this definition")
:   Token value that indicates an [identifier or keyword](../reference/lexical_analysis.html#identifiers).

token.NUMBER[Â¶](#token.NUMBER "Link to this definition")
:   Token value that indicates a [numeric literal](../reference/lexical_analysis.html#numbers)

token.STRING[Â¶](#token.STRING "Link to this definition")
:   Token value that indicates a [string or byte literal](../reference/lexical_analysis.html#strings),
    excluding [formatted string literals](../reference/lexical_analysis.html#f-strings).
    The token string is not interpreted:
    it includes the surrounding quotation marks and the prefix (if given);
    backslashes are included literally, without processing escape sequences.

token.OP[Â¶](#token.OP "Link to this definition")
:   A generic token value that indicates an
    [operator](../reference/lexical_analysis.html#operators) or [delimiter](../reference/lexical_analysis.html#delimiters).

    **CPython implementation detail:** This value is only reported by the [`tokenize`](tokenize.html#module-tokenize "tokenize: Lexical scanner for Python source code.") module.
    Internally, the tokenizer uses
    [exact token types](#token-operators-delimiters) instead.

token.COMMENT[Â¶](#token.COMMENT "Link to this definition")
:   Token value used to indicate a comment.
    The parser ignores `COMMENT` tokens.

token.NEWLINE[Â¶](#token.NEWLINE "Link to this definition")
:   Token value that indicates the end of a [logical line](../reference/lexical_analysis.html#logical-lines).

token.NL[Â¶](#token.NL "Link to this definition")
:   Token value used to indicate a non-terminating newline.
    `NL` tokens are generated when a logical line of code is continued
    over multiple physical lines. The parser ignores `NL` tokens.

token.INDENT[Â¶](#token.INDENT "Link to this definition")
:   Token value used at the beginning of a [logical line](../reference/lexical_analysis.html#logical-lines)
    to indicate the start of an [indented block](../reference/lexical_analysis.html#indentation).

token.DEDENT[Â¶](#token.DEDENT "Link to this definition")
:   Token value used at the beginning of a [logical line](../reference/lexical_analysis.html#logical-lines)
    to indicate the end of an [indented block](../reference/lexical_analysis.html#indentation).

token.FSTRING\_START[Â¶](#token.FSTRING_START "Link to this definition")
:   Token value used to indicate the beginning of an
    [f-string literal](../reference/lexical_analysis.html#f-strings).

    **CPython implementation detail:** The token string includes the prefix and the opening quote(s), but none
    of the contents of the literal.

token.FSTRING\_MIDDLE[Â¶](#token.FSTRING_MIDDLE "Link to this definition")
:   Token value used for literal text inside an [f-string literal](../reference/lexical_analysis.html#f-strings),
    including format specifications.

    **CPython implementation detail:** Replacement fields (that is, the non-literal parts of f-strings) use
    the same tokens as other expressions, and are delimited by
    [`LBRACE`](#token.LBRACE "token.LBRACE"), [`RBRACE`](#token.RBRACE "token.RBRACE"), [`EXCLAMATION`](#token.EXCLAMATION "token.EXCLAMATION") and [`COLON`](#token.COLON "token.COLON")
    tokens.

token.FSTRING\_END[Â¶](#token.FSTRING_END "Link to this definition")
:   Token value used to indicate the end of a [f-string](../reference/lexical_analysis.html#f-strings).

    **CPython implementation detail:** The token string contains the closing quote(s).

token.TSTRING\_START[Â¶](#token.TSTRING_START "Link to this definition")
:   Token value used to indicate the beginning of a template string literal.

    **CPython implementation detail:** The token string includes the prefix and the opening quote(s), but none
    of the contents of the literal.

    Added in version 3.14.

token.TSTRING\_MIDDLE[Â¶](#token.TSTRING_MIDDLE "Link to this definition")
:   Token value used for literal text inside a template string literal
    including format specifications.

    **CPython implementation detail:** Replacement fields (that is, the non-literal parts of t-strings) use
    the same tokens as other expressions, and are delimited by
    [`LBRACE`](#token.LBRACE "token.LBRACE"), [`RBRACE`](#token.RBRACE "token.RBRACE"), [`EXCLAMATION`](#token.EXCLAMATION "token.EXCLAMATION") and [`COLON`](#token.COLON "token.COLON")
    tokens.

    Added in version 3.14.

token.TSTRING\_END[Â¶](#token.TSTRING_END "Link to this definition")
:   Token value used to indicate the end of a template string literal.

    **CPython implementation detail:** The token string contains the closing quote(s).

    Added in version 3.14.

token.ENDMARKER[Â¶](#token.ENDMARKER "Link to this definition")
:   Token value that indicates the end of input.
    Used in [top-level grammar rules](../reference/toplevel_components.html#top-level).

token.ENCODING[Â¶](#token.ENCODING "Link to this definition")
:   Token value that indicates the encoding used to decode the source bytes
    into text. The first token returned by [`tokenize.tokenize()`](tokenize.html#tokenize.tokenize "tokenize.tokenize") will
    always be an `ENCODING` token.

    **CPython implementation detail:** This token type isnât used by the C tokenizer but is needed for
    the [`tokenize`](tokenize.html#module-tokenize "tokenize: Lexical scanner for Python source code.") module.

The following token types are not produced by the [`tokenize`](tokenize.html#module-tokenize "tokenize: Lexical scanner for Python source code.") module,
and are defined for special uses in the tokenizer or parser:

token.TYPE\_IGNORE[Â¶](#token.TYPE_IGNORE "Link to this definition")
:   Token value indicating that a `type: ignore` comment was recognized.
    Such tokens are produced instead of regular [`COMMENT`](#token.COMMENT "token.COMMENT") tokens only
    with the [`PyCF_TYPE_COMMENTS`](ast.html#ast.PyCF_TYPE_COMMENTS "ast.PyCF_TYPE_COMMENTS") flag.

token.TYPE\_COMMENT[Â¶](#token.TYPE_COMMENT "Link to this definition")
:   Token value indicating that a type comment was recognized.
    Such tokens are produced instead of regular [`COMMENT`](#token.COMMENT "token.COMMENT") tokens only
    with the [`PyCF_TYPE_COMMENTS`](ast.html#ast.PyCF_TYPE_COMMENTS "ast.PyCF_TYPE_COMMENTS") flag.

token.SOFT\_KEYWORD[Â¶](#token.SOFT_KEYWORD "Link to this definition")
:   Token value indicating a [soft keyword](../reference/lexical_analysis.html#soft-keywords).

    The tokenizer never produces this value.
    To check for a soft keyword, pass a [`NAME`](#token.NAME "token.NAME") tokenâs string to
    [`keyword.issoftkeyword()`](keyword.html#keyword.issoftkeyword "keyword.issoftkeyword").

token.ERRORTOKEN[Â¶](#token.ERRORTOKEN "Link to this definition")
:   Token value used to indicate wrong input.

    The [`tokenize`](tokenize.html#module-tokenize "tokenize: Lexical scanner for Python source code.") module generally indicates errors by
    raising exceptions instead of emitting this token.
    It can also emit tokens such as [`OP`](#token.OP "token.OP") or [`NAME`](#token.NAME "token.NAME") with strings that
    are later rejected by the parser.

The remaining tokens represent specific [operators](../reference/lexical_analysis.html#operators) and
[delimiters](../reference/lexical_analysis.html#delimiters).
(The [`tokenize`](tokenize.html#module-tokenize "tokenize: Lexical scanner for Python source code.") module reports these as [`OP`](#token.OP "token.OP"); see `exact_type`
in the `tokenize` documentation for details.)

| Token | Value |
| --- | --- |
| token.LPAR[Â¶](#token.LPAR "Link to this definition") | `"("` |
| token.RPAR[Â¶](#token.RPAR "Link to this definition") | `")"` |
| token.LSQB[Â¶](#token.LSQB "Link to this definition") | `"["` |
| token.RSQB[Â¶](#token.RSQB "Link to this definition") | `"]"` |
| token.COLON[Â¶](#token.COLON "Link to this definition") | `":"` |
| token.COMMA[Â¶](#token.COMMA "Link to this definition") | `","` |
| token.SEMI[Â¶](#token.SEMI "Link to this definition") | `";"` |
| token.PLUS[Â¶](#token.PLUS "Link to this definition") | `"+"` |
| token.MINUS[Â¶](#token.MINUS "Link to this definition") | `"-"` |
| token.STAR[Â¶](#token.STAR "Link to this definition") | `"*"` |
| token.SLASH[Â¶](#token.SLASH "Link to this definition") | `"/"` |
| token.VBAR[Â¶](#token.VBAR "Link to this definition") | `"|"` |
| token.AMPER[Â¶](#token.AMPER "Link to this definition") | `"&"` |
| token.LESS[Â¶](#token.LESS "Link to this definition") | `"<"` |
| token.GREATER[Â¶](#token.GREATER "Link to this definition") | `">"` |
| token.EQUAL[Â¶](#token.EQUAL "Link to this definition") | `"="` |
| token.DOT[Â¶](#token.DOT "Link to this definition") | `"."` |
| token.PERCENT[Â¶](#token.PERCENT "Link to this definition") | `"%"` |
| token.LBRACE[Â¶](#token.LBRACE "Link to this definition") | `"{"` |
| token.RBRACE[Â¶](#token.RBRACE "Link to this definition") | `"}"` |
| token.EQEQUAL[Â¶](#token.EQEQUAL "Link to this definition") | `"=="` |
| token.NOTEQUAL[Â¶](#token.NOTEQUAL "Link to this definition") | `"!="` |
| token.LESSEQUAL[Â¶](#token.LESSEQUAL "Link to this definition") | `"<="` |
| token.GREATEREQUAL[Â¶](#token.GREATEREQUAL "Link to this definition") | `">="` |
| token.TILDE[Â¶](#token.TILDE "Link to this definition") | `"~"` |
| token.CIRCUMFLEX[Â¶](#token.CIRCUMFLEX "Link to this definition") | `"^"` |
| token.LEFTSHIFT[Â¶](#token.LEFTSHIFT "Link to this definition") | `"<<"` |
| token.RIGHTSHIFT[Â¶](#token.RIGHTSHIFT "Link to this definition") | `">>"` |
| token.DOUBLESTAR[Â¶](#token.DOUBLESTAR "Link to this definition") | `"**"` |
| token.PLUSEQUAL[Â¶](#token.PLUSEQUAL "Link to this definition") | `"+="` |
| token.MINEQUAL[Â¶](#token.MINEQUAL "Link to this definition") | `"-="` |
| token.STAREQUAL[Â¶](#token.STAREQUAL "Link to this definition") | `"*="` |
| token.SLASHEQUAL[Â¶](#token.SLASHEQUAL "Link to this definition") | `"/="` |
| token.PERCENTEQUAL[Â¶](#token.PERCENTEQUAL "Link to this definition") | `"%="` |
| token.AMPEREQUAL[Â¶](#token.AMPEREQUAL "Link to this definition") | `"&="` |
| token.VBAREQUAL[Â¶](#token.VBAREQUAL "Link to this definition") | `"|="` |
| token.CIRCUMFLEXEQUAL[Â¶](#token.CIRCUMFLEXEQUAL "Link to this definition") | `"^="` |
| token.LEFTSHIFTEQUAL[Â¶](#token.LEFTSHIFTEQUAL "Link to this definition") | `"<<="` |
| token.RIGHTSHIFTEQUAL[Â¶](#token.RIGHTSHIFTEQUAL "Link to this definition") | `">>="` |
| token.DOUBLESTAREQUAL[Â¶](#token.DOUBLESTAREQUAL "Link to this definition") | `"**="` |
| token.DOUBLESLASH[Â¶](#token.DOUBLESLASH "Link to this definition") | `"//"` |
| token.DOUBLESLASHEQUAL[Â¶](#token.DOUBLESLASHEQUAL "Link to this definition") | `"//="` |
| token.AT[Â¶](#token.AT "Link to this definition") | `"@"` |
| token.ATEQUAL[Â¶](#token.ATEQUAL "Link to this definition") | `"@="` |
| token.RARROW[Â¶](#token.RARROW "Link to this definition") | `"->"` |
| token.ELLIPSIS[Â¶](#token.ELLIPSIS "Link to this definition") | `"..."` |
| token.COLONEQUAL[Â¶](#token.COLONEQUAL "Link to this definition") | `":="` |
| token.EXCLAMATION[Â¶](#token.EXCLAMATION "Link to this definition") | `"!"` |

The following non-token constants are provided:

token.N\_TOKENS[Â¶](#token.N_TOKENS "Link to this definition")
:   The number of token types defined in this module.

token.EXACT\_TOKEN\_TYPES[Â¶](#token.EXACT_TOKEN_TYPES "Link to this definition")
:   A dictionary mapping the string representation of a token to its numeric code.

    Added in version 3.8.

Changed in version 3.5: Added `AWAIT` and `ASYNC` tokens.

Changed in version 3.7: Added [`COMMENT`](#token.COMMENT "token.COMMENT"), [`NL`](#token.NL "token.NL") and [`ENCODING`](#token.ENCODING "token.ENCODING") tokens.

Changed in version 3.7: Removed `AWAIT` and `ASYNC` tokens. âasyncâ and âawaitâ are
now tokenized as [`NAME`](#token.NAME "token.NAME") tokens.

Changed in version 3.8: Added [`TYPE_COMMENT`](#token.TYPE_COMMENT "token.TYPE_COMMENT"), [`TYPE_IGNORE`](#token.TYPE_IGNORE "token.TYPE_IGNORE"), [`COLONEQUAL`](#token.COLONEQUAL "token.COLONEQUAL").
Added `AWAIT` and `ASYNC` tokens back (theyâre needed
to support parsing older Python versions for [`ast.parse()`](ast.html#ast.parse "ast.parse") with
`feature_version` set to 6 or lower).

Changed in version 3.12: Added [`EXCLAMATION`](#token.EXCLAMATION "token.EXCLAMATION").

Changed in version 3.13: Removed `AWAIT` and `ASYNC` tokens again.