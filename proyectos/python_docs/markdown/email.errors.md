# `email.errors`: Exception and Defect classes[Â¶](#module-email.errors "Link to this heading")

**Source code:** [Lib/email/errors.py](https://github.com/python/cpython/tree/3.14/Lib/email/errors.py)

---

The following exception classes are defined in the `email.errors` module:

*exception* email.errors.MessageError[Â¶](#email.errors.MessageError "Link to this definition")
:   This is the base class for all exceptions that the [`email`](email.html#module-email "email: Package supporting the parsing, manipulating, and generating email messages.") package can
    raise. It is derived from the standard [`Exception`](exceptions.html#Exception "Exception") class and defines no
    additional methods.

*exception* email.errors.MessageParseError[Â¶](#email.errors.MessageParseError "Link to this definition")
:   This is the base class for exceptions raised by the
    [`Parser`](email.parser.html#email.parser.Parser "email.parser.Parser") class. It is derived from
    [`MessageError`](#email.errors.MessageError "email.errors.MessageError"). This class is also used internally by the parser used
    by [`headerregistry`](email.headerregistry.html#module-email.headerregistry "email.headerregistry: Automatic Parsing of headers based on the field name").

*exception* email.errors.HeaderParseError[Â¶](#email.errors.HeaderParseError "Link to this definition")
:   Raised under some error conditions when parsing the [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html) headers of a
    message, this class is derived from [`MessageParseError`](#email.errors.MessageParseError "email.errors.MessageParseError"). The
    [`set_boundary()`](email.message.html#email.message.EmailMessage.set_boundary "email.message.EmailMessage.set_boundary") method will raise this
    error if the content type is unknown when the method is called.
    [`Header`](email.header.html#email.header.Header "email.header.Header") may raise this error for certain base64
    decoding errors, and when an attempt is made to create a header that appears
    to contain an embedded header (that is, there is what is supposed to be a
    continuation line that has no leading whitespace and looks like a header).

*exception* email.errors.BoundaryError[Â¶](#email.errors.BoundaryError "Link to this definition")
:   Deprecated and no longer used.

*exception* email.errors.MultipartConversionError[Â¶](#email.errors.MultipartConversionError "Link to this definition")
:   Raised if the [`attach()`](email.compat32-message.html#email.message.Message.attach "email.message.Message.attach") method is called
    on an instance of a class derived from
    [`MIMENonMultipart`](email.mime.html#email.mime.nonmultipart.MIMENonMultipart "email.mime.nonmultipart.MIMENonMultipart") (e.g.
    [`MIMEImage`](email.mime.html#email.mime.image.MIMEImage "email.mime.image.MIMEImage")).
    `MultipartConversionError` multiply
    inherits from [`MessageError`](#email.errors.MessageError "email.errors.MessageError") and the built-in [`TypeError`](exceptions.html#TypeError "TypeError").

*exception* email.errors.HeaderWriteError[Â¶](#email.errors.HeaderWriteError "Link to this definition")
:   Raised when an error occurs when the [`generator`](email.generator.html#module-email.generator "email.generator: Generate flat text email messages from a message structure.") outputs
    headers.

*exception* email.errors.MessageDefect[Â¶](#email.errors.MessageDefect "Link to this definition")
:   This is the base class for all defects found when parsing email messages.
    It is derived from [`ValueError`](exceptions.html#ValueError "ValueError").

*exception* email.errors.HeaderDefect[Â¶](#email.errors.HeaderDefect "Link to this definition")
:   This is the base class for all defects found when parsing email headers.
    It is derived from [`MessageDefect`](#email.errors.MessageDefect "email.errors.MessageDefect").

Here is the list of the defects that the [`FeedParser`](email.parser.html#email.parser.FeedParser "email.parser.FeedParser")
can find while parsing messages. Note that the defects are added to the message
where the problem was found, so for example, if a message nested inside a
*multipart/alternative* had a malformed header, that nested message
object would have a defect, but the containing messages would not.

All defect classes are subclassed from [`email.errors.MessageDefect`](#email.errors.MessageDefect "email.errors.MessageDefect").

*exception* email.errors.NoBoundaryInMultipartDefect[Â¶](#email.errors.NoBoundaryInMultipartDefect "Link to this definition")
:   A message claimed to be a multipart, but had no *boundary*
    parameter.

*exception* email.errors.StartBoundaryNotFoundDefect[Â¶](#email.errors.StartBoundaryNotFoundDefect "Link to this definition")
:   The start boundary claimed in the *Content-Type* header was
    never found.

*exception* email.errors.CloseBoundaryNotFoundDefect[Â¶](#email.errors.CloseBoundaryNotFoundDefect "Link to this definition")
:   A start boundary was found, but no corresponding close boundary was ever
    found.

    Added in version 3.3.

*exception* email.errors.FirstHeaderLineIsContinuationDefect[Â¶](#email.errors.FirstHeaderLineIsContinuationDefect "Link to this definition")
:   The message had a continuation line as its first header line.

*exception* email.errors.MisplacedEnvelopeHeaderDefect[Â¶](#email.errors.MisplacedEnvelopeHeaderDefect "Link to this definition")
:   A âUnix Fromâ header was found in the middle of a header block.

*exception* email.errors.MissingHeaderBodySeparatorDefect[Â¶](#email.errors.MissingHeaderBodySeparatorDefect "Link to this definition")
:   A line was found while parsing headers that had no leading white space but
    contained no â:â. Parsing continues assuming that the line represents the
    first line of the body.

    Added in version 3.3.

*exception* email.errors.MalformedHeaderDefect[Â¶](#email.errors.MalformedHeaderDefect "Link to this definition")
:   A header was found that was missing a colon, or was otherwise malformed.

    Deprecated since version 3.3: This defect has not been used for several Python versions.

*exception* email.errors.MultipartInvariantViolationDefect[Â¶](#email.errors.MultipartInvariantViolationDefect "Link to this definition")
:   A message claimed to be a *multipart*, but no subparts were found.
    Note that when a message has this defect, its
    [`is_multipart()`](email.compat32-message.html#email.message.Message.is_multipart "email.message.Message.is_multipart") method may return `False`
    even though its content type claims to be *multipart*.

*exception* email.errors.InvalidBase64PaddingDefect[Â¶](#email.errors.InvalidBase64PaddingDefect "Link to this definition")
:   When decoding a block of base64 encoded bytes, the padding was not correct.
    Enough padding is added to perform the decode, but the resulting decoded
    bytes may be invalid.

*exception* email.errors.InvalidBase64CharactersDefect[Â¶](#email.errors.InvalidBase64CharactersDefect "Link to this definition")
:   When decoding a block of base64 encoded bytes, characters outside the base64
    alphabet were encountered. The characters are ignored, but the resulting
    decoded bytes may be invalid.

*exception* email.errors.InvalidBase64LengthDefect[Â¶](#email.errors.InvalidBase64LengthDefect "Link to this definition")
:   When decoding a block of base64 encoded bytes, the number of non-padding
    base64 characters was invalid (1 more than a multiple of 4). The encoded
    block was kept as-is.

*exception* email.errors.InvalidDateDefect[Â¶](#email.errors.InvalidDateDefect "Link to this definition")
:   When decoding an invalid or unparsable date field. The original value is
    kept as-is.