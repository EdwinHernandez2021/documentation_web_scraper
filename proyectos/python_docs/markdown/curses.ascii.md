# `curses.ascii` â Utilities for ASCII characters[Â¶](#module-curses.ascii "Link to this heading")

**Source code:** [Lib/curses/ascii.py](https://github.com/python/cpython/tree/3.14/Lib/curses/ascii.py)

---

The `curses.ascii` module supplies name constants for ASCII characters and
functions to test membership in various ASCII character classes. The constants
supplied are names for control characters as follows:

| Name | Meaning |
| --- | --- |
| curses.ascii.NUL[Â¶](#curses.ascii.NUL "Link to this definition") |  |
| curses.ascii.SOH[Â¶](#curses.ascii.SOH "Link to this definition") | Start of heading, console interrupt |
| curses.ascii.STX[Â¶](#curses.ascii.STX "Link to this definition") | Start of text |
| curses.ascii.ETX[Â¶](#curses.ascii.ETX "Link to this definition") | End of text |
| curses.ascii.EOT[Â¶](#curses.ascii.EOT "Link to this definition") | End of transmission |
| curses.ascii.ENQ[Â¶](#curses.ascii.ENQ "Link to this definition") | Enquiry, goes with [`ACK`](#curses.ascii.ACK "curses.ascii.ACK") flow control |
| curses.ascii.ACK[Â¶](#curses.ascii.ACK "Link to this definition") | Acknowledgement |
| curses.ascii.BEL[Â¶](#curses.ascii.BEL "Link to this definition") | Bell |
| curses.ascii.BS[Â¶](#curses.ascii.BS "Link to this definition") | Backspace |
| curses.ascii.TAB[Â¶](#curses.ascii.TAB "Link to this definition") | Tab |
| curses.ascii.HT[Â¶](#curses.ascii.HT "Link to this definition") | Alias for [`TAB`](#curses.ascii.TAB "curses.ascii.TAB"): âHorizontal tabâ |
| curses.ascii.LF[Â¶](#curses.ascii.LF "Link to this definition") | Line feed |
| curses.ascii.NL[Â¶](#curses.ascii.NL "Link to this definition") | Alias for [`LF`](#curses.ascii.LF "curses.ascii.LF"): âNew lineâ |
| curses.ascii.VT[Â¶](#curses.ascii.VT "Link to this definition") | Vertical tab |
| curses.ascii.FF[Â¶](#curses.ascii.FF "Link to this definition") | Form feed |
| curses.ascii.CR[Â¶](#curses.ascii.CR "Link to this definition") | Carriage return |
| curses.ascii.SO[Â¶](#curses.ascii.SO "Link to this definition") | Shift-out, begin alternate character set |
| curses.ascii.SI[Â¶](#curses.ascii.SI "Link to this definition") | Shift-in, resume default character set |
| curses.ascii.DLE[Â¶](#curses.ascii.DLE "Link to this definition") | Data-link escape |
| curses.ascii.DC1[Â¶](#curses.ascii.DC1 "Link to this definition") | XON, for flow control |
| curses.ascii.DC2[Â¶](#curses.ascii.DC2 "Link to this definition") | Device control 2, block-mode flow control |
| curses.ascii.DC3[Â¶](#curses.ascii.DC3 "Link to this definition") | XOFF, for flow control |
| curses.ascii.DC4[Â¶](#curses.ascii.DC4 "Link to this definition") | Device control 4 |
| curses.ascii.NAK[Â¶](#curses.ascii.NAK "Link to this definition") | Negative acknowledgement |
| curses.ascii.SYN[Â¶](#curses.ascii.SYN "Link to this definition") | Synchronous idle |
| curses.ascii.ETB[Â¶](#curses.ascii.ETB "Link to this definition") | End transmission block |
| curses.ascii.CAN[Â¶](#curses.ascii.CAN "Link to this definition") | Cancel |
| curses.ascii.EM[Â¶](#curses.ascii.EM "Link to this definition") | End of medium |
| curses.ascii.SUB[Â¶](#curses.ascii.SUB "Link to this definition") | Substitute |
| curses.ascii.ESC[Â¶](#curses.ascii.ESC "Link to this definition") | Escape |
| curses.ascii.FS[Â¶](#curses.ascii.FS "Link to this definition") | File separator |
| curses.ascii.GS[Â¶](#curses.ascii.GS "Link to this definition") | Group separator |
| curses.ascii.RS[Â¶](#curses.ascii.RS "Link to this definition") | Record separator, block-mode terminator |
| curses.ascii.US[Â¶](#curses.ascii.US "Link to this definition") | Unit separator |
| curses.ascii.SP[Â¶](#curses.ascii.SP "Link to this definition") | Space |
| curses.ascii.DEL[Â¶](#curses.ascii.DEL "Link to this definition") | Delete |

Note that many of these have little practical significance in modern usage. The
mnemonics derive from teleprinter conventions that predate digital computers.

The module supplies the following functions, patterned on those in the standard
C library:

curses.ascii.isalnum(*c*)[Â¶](#curses.ascii.isalnum "Link to this definition")
:   Checks for an ASCII alphanumeric character; it is equivalent to `isalpha(c) or
    isdigit(c)`.

curses.ascii.isalpha(*c*)[Â¶](#curses.ascii.isalpha "Link to this definition")
:   Checks for an ASCII alphabetic character; it is equivalent to `isupper(c) or
    islower(c)`.

curses.ascii.isascii(*c*)[Â¶](#curses.ascii.isascii "Link to this definition")
:   Checks for a character value that fits in the 7-bit ASCII set.

curses.ascii.isblank(*c*)[Â¶](#curses.ascii.isblank "Link to this definition")
:   Checks for an ASCII whitespace character; space or horizontal tab.

curses.ascii.iscntrl(*c*)[Â¶](#curses.ascii.iscntrl "Link to this definition")
:   Checks for an ASCII control character (in the range 0x00 to 0x1f or 0x7f).

curses.ascii.isdigit(*c*)[Â¶](#curses.ascii.isdigit "Link to this definition")
:   Checks for an ASCII decimal digit, `'0'` through `'9'`. This is equivalent
    to `c in string.digits`.

curses.ascii.isgraph(*c*)[Â¶](#curses.ascii.isgraph "Link to this definition")
:   Checks for ASCII any printable character except space.

curses.ascii.islower(*c*)[Â¶](#curses.ascii.islower "Link to this definition")
:   Checks for an ASCII lower-case character.

curses.ascii.isprint(*c*)[Â¶](#curses.ascii.isprint "Link to this definition")
:   Checks for any ASCII printable character including space.

curses.ascii.ispunct(*c*)[Â¶](#curses.ascii.ispunct "Link to this definition")
:   Checks for any printable ASCII character which is not a space or an alphanumeric
    character.

curses.ascii.isspace(*c*)[Â¶](#curses.ascii.isspace "Link to this definition")
:   Checks for ASCII white-space characters; space, line feed, carriage return, form
    feed, horizontal tab, vertical tab.

curses.ascii.isupper(*c*)[Â¶](#curses.ascii.isupper "Link to this definition")
:   Checks for an ASCII uppercase letter.

curses.ascii.isxdigit(*c*)[Â¶](#curses.ascii.isxdigit "Link to this definition")
:   Checks for an ASCII hexadecimal digit. This is equivalent to `c in
    string.hexdigits`.

curses.ascii.isctrl(*c*)[Â¶](#curses.ascii.isctrl "Link to this definition")
:   Checks for an ASCII control character (ordinal values 0 to 31).

curses.ascii.ismeta(*c*)[Â¶](#curses.ascii.ismeta "Link to this definition")
:   Checks for a non-ASCII character (ordinal values 0x80 and above).

These functions accept either integers or single-character strings; when the argument is a
string, it is first converted using the built-in function [`ord()`](functions.html#ord "ord").

Note that all these functions check ordinal bit values derived from the
character of the string you pass in; they do not actually know anything about
the host machineâs character encoding.

The following two functions take either a single-character string or integer
byte value; they return a value of the same type.

curses.ascii.ascii(*c*)[Â¶](#curses.ascii.ascii "Link to this definition")
:   Return the ASCII value corresponding to the low 7 bits of *c*.

curses.ascii.ctrl(*c*)[Â¶](#curses.ascii.ctrl "Link to this definition")
:   Return the control character corresponding to the given character (the character
    bit value is bitwise-anded with 0x1f).

curses.ascii.alt(*c*)[Â¶](#curses.ascii.alt "Link to this definition")
:   Return the 8-bit character corresponding to the given ASCII character (the
    character bit value is bitwise-ored with 0x80).

The following function takes either a single-character string or integer value;
it returns a string.

curses.ascii.unctrl(*c*)[Â¶](#curses.ascii.unctrl "Link to this definition")
:   Return a string representation of the ASCII character *c*. If *c* is printable,
    this string is the character itself. If the character is a control character
    (0x00â0x1f) the string consists of a caret (`'^'`) followed by the
    corresponding uppercase letter. If the character is an ASCII delete (0x7f) the
    string is `'^?'`. If the character has its meta bit (0x80) set, the meta bit
    is stripped, the preceding rules applied, and `'!'` prepended to the result.

curses.ascii.controlnames[Â¶](#curses.ascii.controlnames "Link to this definition")
:   A 33-element string array that contains the ASCII mnemonics for the thirty-two
    ASCII control characters from 0 (NUL) to 0x1f (US), in order, plus the mnemonic
    `SP` for the space character.