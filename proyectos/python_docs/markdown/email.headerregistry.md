# `email.headerregistry`: Custom Header Objects[Â¶](#module-email.headerregistry "Link to this heading")

**Source code:** [Lib/email/headerregistry.py](https://github.com/python/cpython/tree/3.14/Lib/email/headerregistry.py)

---

Added in version 3.6: [[1]](#id2)

Headers are represented by customized subclasses of [`str`](stdtypes.html#str "str"). The
particular class used to represent a given header is determined by the
[`header_factory`](email.policy.html#email.policy.EmailPolicy.header_factory "email.policy.EmailPolicy.header_factory") of the [`policy`](email.policy.html#module-email.policy "email.policy: Controlling the parsing and generating of messages") in
effect when the headers are created. This section documents the particular
`header_factory` implemented by the email package for handling [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html)
compliant email messages, which not only provides customized header objects for
various header types, but also provides an extension mechanism for applications
to add their own custom header types.

When using any of the policy objects derived from
[`EmailPolicy`](email.policy.html#email.policy.EmailPolicy "email.policy.EmailPolicy"), all headers are produced by
[`HeaderRegistry`](#email.headerregistry.HeaderRegistry "email.headerregistry.HeaderRegistry") and have [`BaseHeader`](#email.headerregistry.BaseHeader "email.headerregistry.BaseHeader") as their last base
class. Each header class has an additional base class that is determined by
the type of the header. For example, many headers have the class
[`UnstructuredHeader`](#email.headerregistry.UnstructuredHeader "email.headerregistry.UnstructuredHeader") as their other base class. The specialized second
class for a header is determined by the name of the header, using a lookup
table stored in the `HeaderRegistry`. All of this is managed
transparently for the typical application program, but interfaces are provided
for modifying the default behavior for use by more complex applications.

The sections below first document the header base classes and their attributes,
followed by the API for modifying the behavior of [`HeaderRegistry`](#email.headerregistry.HeaderRegistry "email.headerregistry.HeaderRegistry"), and
finally the support classes used to represent the data parsed from structured
headers.

*class* email.headerregistry.BaseHeader(*name*, *value*)[Â¶](#email.headerregistry.BaseHeader "Link to this definition")
:   *name* and *value* are passed to `BaseHeader` from the
    [`header_factory`](email.policy.html#email.policy.EmailPolicy.header_factory "email.policy.EmailPolicy.header_factory") call. The string value of
    any header object is the *value* fully decoded to unicode.

    This base class defines the following read-only properties:

    name[Â¶](#email.headerregistry.BaseHeader.name "Link to this definition")
    :   The name of the header (the portion of the field before the â:â). This
        is exactly the value passed in the
        [`header_factory`](email.policy.html#email.policy.EmailPolicy.header_factory "email.policy.EmailPolicy.header_factory") call for *name*; that
        is, case is preserved.

    defects[Â¶](#email.headerregistry.BaseHeader.defects "Link to this definition")
    :   A tuple of [`HeaderDefect`](email.errors.html#email.errors.HeaderDefect "email.errors.HeaderDefect") instances reporting any
        RFC compliance problems found during parsing. The email package tries to
        be complete about detecting compliance issues. See the [`errors`](email.errors.html#module-email.errors "email.errors: The exception classes used by the email package.")
        module for a discussion of the types of defects that may be reported.

    max\_count[Â¶](#email.headerregistry.BaseHeader.max_count "Link to this definition")
    :   The maximum number of headers of this type that can have the same
        `name`. A value of `None` means unlimited. The `BaseHeader` value
        for this attribute is `None`; it is expected that specialized header
        classes will override this value as needed.

    `BaseHeader` also provides the following method, which is called by the
    email library code and should not in general be called by application
    programs:

    fold(*\**, *policy*)[Â¶](#email.headerregistry.BaseHeader.fold "Link to this definition")
    :   Return a string containing [`linesep`](email.policy.html#email.policy.Policy.linesep "email.policy.Policy.linesep")
        characters as required to correctly fold the header according to
        *policy*. A [`cte_type`](email.policy.html#email.policy.Policy.cte_type "email.policy.Policy.cte_type") of `8bit` will be
        treated as if it were `7bit`, since headers may not contain arbitrary
        binary data. If [`utf8`](email.policy.html#email.policy.EmailPolicy.utf8 "email.policy.EmailPolicy.utf8") is `False`,
        non-ASCII data will be [**RFC 2047**](https://datatracker.ietf.org/doc/html/rfc2047.html) encoded.

    `BaseHeader` by itself cannot be used to create a header object. It
    defines a protocol that each specialized header cooperates with in order to
    produce the header object. Specifically, `BaseHeader` requires that
    the specialized class provide a [`classmethod()`](functions.html#classmethod "classmethod") named `parse`. This
    method is called as follows:

    ```
    parse(string, kwds)
    ```

    `kwds` is a dictionary containing one pre-initialized key, `defects`.
    `defects` is an empty list. The parse method should append any detected
    defects to this list. On return, the `kwds` dictionary *must* contain
    values for at least the keys `decoded` and `defects`. `decoded`
    should be the string value for the header (that is, the header value fully
    decoded to unicode). The parse method should assume that *string* may
    contain content-transfer-encoded parts, but should correctly handle all valid
    unicode characters as well so that it can parse un-encoded header values.

    `BaseHeader`âs `__new__` then creates the header instance, and calls its
    `init` method. The specialized class only needs to provide an `init`
    method if it wishes to set additional attributes beyond those provided by
    `BaseHeader` itself. Such an `init` method should look like this:

    ```
    def init(self, /, *args, **kw):
        self._myattr = kw.pop('myattr')
        super().init(*args, **kw)
    ```

    That is, anything extra that the specialized class puts in to the `kwds`
    dictionary should be removed and handled, and the remaining contents of
    `kw` (and `args`) passed to the `BaseHeader` `init` method.

*class* email.headerregistry.UnstructuredHeader[Â¶](#email.headerregistry.UnstructuredHeader "Link to this definition")
:   An âunstructuredâ header is the default type of header in [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html).
    Any header that does not have a specified syntax is treated as
    unstructured. The classic example of an unstructured header is the
    *Subject* header.

    In [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html), an unstructured header is a run of arbitrary text in the
    ASCII character set. [**RFC 2047**](https://datatracker.ietf.org/doc/html/rfc2047.html), however, has an [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html) compatible
    mechanism for encoding non-ASCII text as ASCII characters within a header
    value. When a *value* containing encoded words is passed to the
    constructor, the `UnstructuredHeader` parser converts such encoded words
    into unicode, following the [**RFC 2047**](https://datatracker.ietf.org/doc/html/rfc2047.html) rules for unstructured text. The
    parser uses heuristics to attempt to decode certain non-compliant encoded
    words. Defects are registered in such cases, as well as defects for issues
    such as invalid characters within the encoded words or the non-encoded text.

    This header type provides no additional attributes.

*class* email.headerregistry.DateHeader[Â¶](#email.headerregistry.DateHeader "Link to this definition")
:   [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html) specifies a very specific format for dates within email headers.
    The `DateHeader` parser recognizes that date format, as well as
    recognizing a number of variant forms that are sometimes found âin the
    wildâ.

    This header type provides the following additional attributes:

    datetime[Â¶](#email.headerregistry.DateHeader.datetime "Link to this definition")
    :   If the header value can be recognized as a valid date of one form or
        another, this attribute will contain a [`datetime`](datetime.html#datetime.datetime "datetime.datetime")
        instance representing that date. If the timezone of the input date is
        specified as `-0000` (indicating it is in UTC but contains no
        information about the source timezone), then [`datetime`](#email.headerregistry.DateHeader.datetime "email.headerregistry.DateHeader.datetime") will be a
        naive `datetime`. If a specific timezone offset is
        found (including `+0000`), then `datetime` will contain an aware
        `datetime` that uses [`datetime.timezone`](datetime.html#datetime.timezone "datetime.timezone") to record the timezone
        offset.

    The `decoded` value of the header is determined by formatting the
    `datetime` according to the [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html) rules; that is, it is set to:

    ```
    email.utils.format_datetime(self.datetime)
    ```

    When creating a `DateHeader`, *value* may be
    [`datetime`](datetime.html#datetime.datetime "datetime.datetime") instance. This means, for example, that
    the following code is valid and does what one would expect:

    ```
    msg['Date'] = datetime(2011, 7, 15, 21)
    ```

    Because this is a naive `datetime` it will be interpreted as a UTC
    timestamp, and the resulting value will have a timezone of `-0000`. Much
    more useful is to use the [`localtime()`](email.utils.html#email.utils.localtime "email.utils.localtime") function from the
    [`utils`](email.utils.html#module-email.utils "email.utils: Miscellaneous email package utilities.") module:

    ```
    msg['Date'] = utils.localtime()
    ```

    This example sets the date header to the current time and date using
    the current timezone offset.

*class* email.headerregistry.AddressHeader[Â¶](#email.headerregistry.AddressHeader "Link to this definition")
:   Address headers are one of the most complex structured header types.
    The `AddressHeader` class provides a generic interface to any address
    header.

    This header type provides the following additional attributes:

    groups[Â¶](#email.headerregistry.AddressHeader.groups "Link to this definition")
    :   A tuple of [`Group`](#email.headerregistry.Group "email.headerregistry.Group") objects encoding the
        addresses and groups found in the header value. Addresses that are
        not part of a group are represented in this list as single-address
        `Groups` whose [`display_name`](#email.headerregistry.Group.display_name "email.headerregistry.Group.display_name") is `None`.

    addresses[Â¶](#email.headerregistry.AddressHeader.addresses "Link to this definition")
    :   A tuple of [`Address`](#email.headerregistry.Address "email.headerregistry.Address") objects encoding all
        of the individual addresses from the header value. If the header value
        contains any groups, the individual addresses from the group are included
        in the list at the point where the group occurs in the value (that is,
        the list of addresses is âflattenedâ into a one dimensional list).

    The `decoded` value of the header will have all encoded words decoded to
    unicode. [`idna`](codecs.html#module-encodings.idna "encodings.idna: Internationalized Domain Names implementation") encoded domain names are also decoded to
    unicode. The `decoded` value is set by [joining](stdtypes.html#meth-str-join) the
    [`str`](stdtypes.html#str "str") value of the elements of the `groups` attribute with `',
    '`.

    A list of [`Address`](#email.headerregistry.Address "email.headerregistry.Address") and [`Group`](#email.headerregistry.Group "email.headerregistry.Group") objects in any combination
    may be used to set the value of an address header. `Group` objects whose
    `display_name` is `None` will be interpreted as single addresses, which
    allows an address list to be copied with groups intact by using the list
    obtained from the `groups` attribute of the source header.

*class* email.headerregistry.SingleAddressHeader[Â¶](#email.headerregistry.SingleAddressHeader "Link to this definition")
:   A subclass of [`AddressHeader`](#email.headerregistry.AddressHeader "email.headerregistry.AddressHeader") that adds one
    additional attribute:

    address[Â¶](#email.headerregistry.SingleAddressHeader.address "Link to this definition")
    :   The single address encoded by the header value. If the header value
        actually contains more than one address (which would be a violation of
        the RFC under the default [`policy`](email.policy.html#module-email.policy "email.policy: Controlling the parsing and generating of messages")), accessing this attribute
        will result in a [`ValueError`](exceptions.html#ValueError "ValueError").

Many of the above classes also have a `Unique` variant (for example,
`UniqueUnstructuredHeader`). The only difference is that in the `Unique`
variant, [`max_count`](#email.headerregistry.BaseHeader.max_count "email.headerregistry.BaseHeader.max_count") is set to 1.

*class* email.headerregistry.MIMEVersionHeader[Â¶](#email.headerregistry.MIMEVersionHeader "Link to this definition")
:   There is really only one valid value for the *MIME-Version*
    header, and that is `1.0`. For future proofing, this header class
    supports other valid version numbers. If a version number has a valid value
    per [**RFC 2045**](https://datatracker.ietf.org/doc/html/rfc2045.html), then the header object will have non-`None` values for
    the following attributes:

    version[Â¶](#email.headerregistry.MIMEVersionHeader.version "Link to this definition")
    :   The version number as a string, with any whitespace and/or comments
        removed.

    major[Â¶](#email.headerregistry.MIMEVersionHeader.major "Link to this definition")
    :   The major version number as an integer

    minor[Â¶](#email.headerregistry.MIMEVersionHeader.minor "Link to this definition")
    :   The minor version number as an integer

*class* email.headerregistry.ParameterizedMIMEHeader[Â¶](#email.headerregistry.ParameterizedMIMEHeader "Link to this definition")
:   MIME headers all start with the prefix âContent-â. Each specific header has
    a certain value, described under the class for that header. Some can
    also take a list of supplemental parameters, which have a common format.
    This class serves as a base for all the MIME headers that take parameters.

    params[Â¶](#email.headerregistry.ParameterizedMIMEHeader.params "Link to this definition")
    :   A dictionary mapping parameter names to parameter values.

*class* email.headerregistry.ContentTypeHeader[Â¶](#email.headerregistry.ContentTypeHeader "Link to this definition")
:   A [`ParameterizedMIMEHeader`](#email.headerregistry.ParameterizedMIMEHeader "email.headerregistry.ParameterizedMIMEHeader") class that handles the
    *Content-Type* header.

    content\_type[Â¶](#email.headerregistry.ContentTypeHeader.content_type "Link to this definition")
    :   The content type string, in the form `maintype/subtype`.

    maintype[Â¶](#email.headerregistry.ContentTypeHeader.maintype "Link to this definition")

    subtype[Â¶](#email.headerregistry.ContentTypeHeader.subtype "Link to this definition")

*class* email.headerregistry.ContentDispositionHeader[Â¶](#email.headerregistry.ContentDispositionHeader "Link to this definition")
:   A [`ParameterizedMIMEHeader`](#email.headerregistry.ParameterizedMIMEHeader "email.headerregistry.ParameterizedMIMEHeader") class that handles the
    *Content-Disposition* header.

    content\_disposition[Â¶](#email.headerregistry.ContentDispositionHeader.content_disposition "Link to this definition")
    :   `inline` and `attachment` are the only valid values in common use.

*class* email.headerregistry.ContentTransferEncodingHeader[Â¶](#email.headerregistry.ContentTransferEncodingHeader "Link to this definition")
:   Handles the *Content-Transfer-Encoding* header.

    cte[Â¶](#email.headerregistry.ContentTransferEncodingHeader.cte "Link to this definition")
    :   Valid values are `7bit`, `8bit`, `base64`, and
        `quoted-printable`. See [**RFC 2045**](https://datatracker.ietf.org/doc/html/rfc2045.html) for more information.

*class* email.headerregistry.HeaderRegistry(*base\_class=BaseHeader*, *default\_class=UnstructuredHeader*, *use\_default\_map=True*)[Â¶](#email.headerregistry.HeaderRegistry "Link to this definition")
:   This is the factory used by [`EmailPolicy`](email.policy.html#email.policy.EmailPolicy "email.policy.EmailPolicy") by default.
    `HeaderRegistry` builds the class used to create a header instance
    dynamically, using *base\_class* and a specialized class retrieved from a
    registry that it holds. When a given header name does not appear in the
    registry, the class specified by *default\_class* is used as the specialized
    class. When *use\_default\_map* is `True` (the default), the standard
    mapping of header names to classes is copied in to the registry during
    initialization. *base\_class* is always the last class in the generated
    classâs [`__bases__`](../reference/datamodel.html#type.__bases__ "type.__bases__") list.

    The default mappings are:

    > subject:
    > :   UniqueUnstructuredHeader
    >
    > date:
    > :   UniqueDateHeader
    >
    > resent-date:
    > :   DateHeader
    >
    > orig-date:
    > :   UniqueDateHeader
    >
    > sender:
    > :   UniqueSingleAddressHeader
    >
    > resent-sender:
    > :   SingleAddressHeader
    >
    > to:
    > :   UniqueAddressHeader
    >
    > resent-to:
    > :   AddressHeader
    >
    > cc:
    > :   UniqueAddressHeader
    >
    > resent-cc:
    > :   AddressHeader
    >
    > bcc:
    > :   UniqueAddressHeader
    >
    > resent-bcc:
    > :   AddressHeader
    >
    > from:
    > :   UniqueAddressHeader
    >
    > resent-from:
    > :   AddressHeader
    >
    > reply-to:
    > :   UniqueAddressHeader
    >
    > mime-version:
    > :   MIMEVersionHeader
    >
    > content-type:
    > :   ContentTypeHeader
    >
    > content-disposition:
    > :   ContentDispositionHeader
    >
    > content-transfer-encoding:
    > :   ContentTransferEncodingHeader
    >
    > message-id:
    > :   MessageIDHeader

    `HeaderRegistry` has the following methods:

    map\_to\_type(*self*, *name*, *cls*)[Â¶](#email.headerregistry.HeaderRegistry.map_to_type "Link to this definition")
    :   *name* is the name of the header to be mapped. It will be converted to
        lower case in the registry. *cls* is the specialized class to be used,
        along with *base\_class*, to create the class used to instantiate headers
        that match *name*.

    \_\_getitem\_\_(*name*)[Â¶](#email.headerregistry.HeaderRegistry.__getitem__ "Link to this definition")
    :   Construct and return a class to handle creating a *name* header.

    \_\_call\_\_(*name*, *value*)[Â¶](#email.headerregistry.HeaderRegistry.__call__ "Link to this definition")
    :   Retrieves the specialized header associated with *name* from the
        registry (using *default\_class* if *name* does not appear in the
        registry) and composes it with *base\_class* to produce a class,
        calls the constructed classâs constructor, passing it the same
        argument list, and finally returns the class instance created thereby.

The following classes are the classes used to represent data parsed from
structured headers and can, in general, be used by an application program to
construct structured values to assign to specific headers.

*class* email.headerregistry.Address(*display\_name=''*, *username=''*, *domain=''*, *addr\_spec=None*)[Â¶](#email.headerregistry.Address "Link to this definition")
:   The class used to represent an email address. The general form of an
    address is:

    ```
    [display_name] <username@domain>
    ```

    or:

    ```
    username@domain
    ```

    where each part must conform to specific syntax rules spelled out in
    [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html).

    As a convenience *addr\_spec* can be specified instead of *username* and
    *domain*, in which case *username* and *domain* will be parsed from the
    *addr\_spec*. An *addr\_spec* must be a properly RFC quoted string; if it is
    not `Address` will raise an error. Unicode characters are allowed and
    will be property encoded when serialized. However, per the RFCs, unicode is
    *not* allowed in the username portion of the address.

    display\_name[Â¶](#email.headerregistry.Address.display_name "Link to this definition")
    :   The display name portion of the address, if any, with all quoting
        removed. If the address does not have a display name, this attribute
        will be an empty string.

    username[Â¶](#email.headerregistry.Address.username "Link to this definition")
    :   The `username` portion of the address, with all quoting removed.

    domain[Â¶](#email.headerregistry.Address.domain "Link to this definition")
    :   The `domain` portion of the address.

    addr\_spec[Â¶](#email.headerregistry.Address.addr_spec "Link to this definition")
    :   The `username@domain` portion of the address, correctly quoted
        for use as a bare address (the second form shown above). This
        attribute is not mutable.

    \_\_str\_\_()[Â¶](#email.headerregistry.Address.__str__ "Link to this definition")
    :   The `str` value of the object is the address quoted according to
        [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html) rules, but with no Content Transfer Encoding of any non-ASCII
        characters.

    To support SMTP ([**RFC 5321**](https://datatracker.ietf.org/doc/html/rfc5321.html)), `Address` handles one special case: if
    `username` and `domain` are both the empty string (or `None`), then
    the string value of the `Address` is `<>`.

*class* email.headerregistry.Group(*display\_name=None*, *addresses=None*)[Â¶](#email.headerregistry.Group "Link to this definition")
:   The class used to represent an address group. The general form of an
    address group is:

    ```
    display_name: [address-list];
    ```

    As a convenience for processing lists of addresses that consist of a mixture
    of groups and single addresses, a `Group` may also be used to represent
    single addresses that are not part of a group by setting *display\_name* to
    `None` and providing a list of the single address as *addresses*.

    display\_name[Â¶](#email.headerregistry.Group.display_name "Link to this definition")
    :   The `display_name` of the group. If it is `None` and there is
        exactly one `Address` in `addresses`, then the `Group` represents a
        single address that is not in a group.

    addresses[Â¶](#email.headerregistry.Group.addresses "Link to this definition")
    :   A possibly empty tuple of [`Address`](#email.headerregistry.Address "email.headerregistry.Address") objects representing the
        addresses in the group.

    \_\_str\_\_()[Â¶](#email.headerregistry.Group.__str__ "Link to this definition")
    :   The `str` value of a `Group` is formatted according to [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html),
        but with no Content Transfer Encoding of any non-ASCII characters. If
        `display_name` is none and there is a single `Address` in the
        `addresses` list, the `str` value will be the same as the `str` of
        that single `Address`.

Footnotes

[[1](#id1)]

Originally added in 3.3 as a [provisional module](../glossary.html#term-provisional-package)