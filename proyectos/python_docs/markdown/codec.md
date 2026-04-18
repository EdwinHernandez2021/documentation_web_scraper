# Codec registry and support functions[Â¶](#codec-registry-and-support-functions "Link to this heading")

int PyCodec\_Register([PyObject](structures.html#c.PyObject "PyObject") \*search\_function)[Â¶](#c.PyCodec_Register "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Register a new codec search function.

    As a side effect, this tries to load the `encodings` package, if not yet
    done, to make sure that it is always first in the list of search functions.

int PyCodec\_Unregister([PyObject](structures.html#c.PyObject "PyObject") \*search\_function)[Â¶](#c.PyCodec_Unregister "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Unregister a codec search function and clear the registryâs cache.
    If the search function is not registered, do nothing.
    Return 0 on success. Raise an exception and return -1 on error.

    Added in version 3.10.

int PyCodec\_KnownEncoding(const char \*encoding)[Â¶](#c.PyCodec_KnownEncoding "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return `1` or `0` depending on whether there is a registered codec for
    the given *encoding*. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_Encode([PyObject](structures.html#c.PyObject "PyObject") \*object, const char \*encoding, const char \*errors)[Â¶](#c.PyCodec_Encode "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Generic codec based encoding API.

    *object* is passed through the encoder function found for the given
    *encoding* using the error handling method defined by *errors*. *errors* may
    be `NULL` to use the default method defined for the codec. Raises a
    [`LookupError`](../library/exceptions.html#LookupError "LookupError") if no encoder can be found.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_Decode([PyObject](structures.html#c.PyObject "PyObject") \*object, const char \*encoding, const char \*errors)[Â¶](#c.PyCodec_Decode "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Generic codec based decoding API.

    *object* is passed through the decoder function found for the given
    *encoding* using the error handling method defined by *errors*. *errors* may
    be `NULL` to use the default method defined for the codec. Raises a
    [`LookupError`](../library/exceptions.html#LookupError "LookupError") if no decoder can be found.

## Codec lookup API[Â¶](#codec-lookup-api "Link to this heading")

In the following functions, the *encoding* string is looked up converted to all
lower-case characters, which makes encodings looked up through this mechanism
effectively case-insensitive. If no codec is found, a [`KeyError`](../library/exceptions.html#KeyError "KeyError") is set
and `NULL` returned.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_Encoder(const char \*encoding)[Â¶](#c.PyCodec_Encoder "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Get an encoder function for the given *encoding*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_Decoder(const char \*encoding)[Â¶](#c.PyCodec_Decoder "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Get a decoder function for the given *encoding*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_IncrementalEncoder(const char \*encoding, const char \*errors)[Â¶](#c.PyCodec_IncrementalEncoder "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Get an [`IncrementalEncoder`](../library/codecs.html#codecs.IncrementalEncoder "codecs.IncrementalEncoder") object for the given *encoding*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_IncrementalDecoder(const char \*encoding, const char \*errors)[Â¶](#c.PyCodec_IncrementalDecoder "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Get an [`IncrementalDecoder`](../library/codecs.html#codecs.IncrementalDecoder "codecs.IncrementalDecoder") object for the given *encoding*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_StreamReader(const char \*encoding, [PyObject](structures.html#c.PyObject "PyObject") \*stream, const char \*errors)[Â¶](#c.PyCodec_StreamReader "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Get a [`StreamReader`](../library/codecs.html#codecs.StreamReader "codecs.StreamReader") factory function for the given *encoding*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_StreamWriter(const char \*encoding, [PyObject](structures.html#c.PyObject "PyObject") \*stream, const char \*errors)[Â¶](#c.PyCodec_StreamWriter "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Get a [`StreamWriter`](../library/codecs.html#codecs.StreamWriter "codecs.StreamWriter") factory function for the given *encoding*.

## Registry API for Unicode encoding error handlers[Â¶](#registry-api-for-unicode-encoding-error-handlers "Link to this heading")

int PyCodec\_RegisterError(const char \*name, [PyObject](structures.html#c.PyObject "PyObject") \*error)[Â¶](#c.PyCodec_RegisterError "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Register the error handling callback function *error* under the given *name*.
    This callback function will be called by a codec when it encounters
    unencodable characters/undecodable bytes and *name* is specified as the error
    parameter in the call to the encode/decode function.

    The callback gets a single argument, an instance of
    [`UnicodeEncodeError`](../library/exceptions.html#UnicodeEncodeError "UnicodeEncodeError"), [`UnicodeDecodeError`](../library/exceptions.html#UnicodeDecodeError "UnicodeDecodeError") or
    [`UnicodeTranslateError`](../library/exceptions.html#UnicodeTranslateError "UnicodeTranslateError") that holds information about the problematic
    sequence of characters or bytes and their offset in the original string (see
    [Unicode Exception Objects](exceptions.html#unicodeexceptions) for functions to extract this information). The
    callback must either raise the given exception, or return a two-item tuple
    containing the replacement for the problematic sequence, and an integer
    giving the offset in the original string at which encoding/decoding should be
    resumed.

    Return `0` on success, `-1` on error.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_LookupError(const char \*name)[Â¶](#c.PyCodec_LookupError "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Lookup the error handling callback function registered under *name*. As a
    special case `NULL` can be passed, in which case the error handling callback
    for âstrictâ will be returned.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_StrictErrors([PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyCodec_StrictErrors "Link to this definition")
:   *Return value: Always NULL.* *Part of the [Stable ABI](stable.html#stable).*

    Raise *exc* as an exception.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_IgnoreErrors([PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyCodec_IgnoreErrors "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Ignore the unicode error, skipping the faulty input.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_ReplaceErrors([PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyCodec_ReplaceErrors "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Replace the unicode encode error with `?` or `U+FFFD`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_XMLCharRefReplaceErrors([PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyCodec_XMLCharRefReplaceErrors "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Replace the unicode encode error with XML character references.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_BackslashReplaceErrors([PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyCodec_BackslashReplaceErrors "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Replace the unicode encode error with backslash escapes (`\x`, `\u` and
    `\U`).

[PyObject](structures.html#c.PyObject "PyObject") \*PyCodec\_NameReplaceErrors([PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyCodec_NameReplaceErrors "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Replace the unicode encode error with `\N{...}` escapes.

    Added in version 3.5.

## Codec utility variables[Â¶](#codec-utility-variables "Link to this heading")

const char \*Py\_hexdigits[Â¶](#c.Py_hexdigits "Link to this definition")
:   A string constant containing the lowercase hexadecimal digits: `"0123456789abcdef"`.

    Added in version 3.3.