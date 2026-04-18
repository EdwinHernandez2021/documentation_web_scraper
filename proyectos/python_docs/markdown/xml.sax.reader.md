# `xml.sax.xmlreader` â Interface for XML parsers[Â¶](#module-xml.sax.xmlreader "Link to this heading")

**Source code:** [Lib/xml/sax/xmlreader.py](https://github.com/python/cpython/tree/3.14/Lib/xml/sax/xmlreader.py)

---

SAX parsers implement the [`XMLReader`](#xml.sax.xmlreader.XMLReader "xml.sax.xmlreader.XMLReader") interface. They are implemented in
a Python module, which must provide a function `create_parser()`. This
function is invoked by [`xml.sax.make_parser()`](xml.sax.html#xml.sax.make_parser "xml.sax.make_parser") with no arguments to create
a new parser object.

*class* xml.sax.xmlreader.XMLReader[Â¶](#xml.sax.xmlreader.XMLReader "Link to this definition")
:   Base class which can be inherited by SAX parsers.

*class* xml.sax.xmlreader.IncrementalParser[Â¶](#xml.sax.xmlreader.IncrementalParser "Link to this definition")
:   In some cases, it is desirable not to parse an input source at once, but to feed
    chunks of the document as they get available. Note that the reader will normally
    not read the entire file, but read it in chunks as well; still `parse()`
    wonât return until the entire document is processed. So these interfaces should
    be used if the blocking behaviour of `parse()` is not desirable.

    When the parser is instantiated it is ready to begin accepting data from the
    feed method immediately. After parsing has been finished with a call to close
    the reset method must be called to make the parser ready to accept new data,
    either from feed or using the parse method.

    Note that these methods must *not* be called during parsing, that is, after
    parse has been called and before it returns.

    By default, the class also implements the parse method of the XMLReader
    interface using the feed, close and reset methods of the IncrementalParser
    interface as a convenience to SAX 2.0 driver writers.

*class* xml.sax.xmlreader.Locator[Â¶](#xml.sax.xmlreader.Locator "Link to this definition")
:   Interface for associating a SAX event with a document location. A locator object
    will return valid results only during calls to DocumentHandler methods; at any
    other time, the results are unpredictable. If information is not available,
    methods may return `None`.

*class* xml.sax.xmlreader.InputSource(*system\_id=None*)[Â¶](#xml.sax.xmlreader.InputSource "Link to this definition")
:   Encapsulation of the information needed by the [`XMLReader`](#xml.sax.xmlreader.XMLReader "xml.sax.xmlreader.XMLReader") to read
    entities.

    This class may include information about the public identifier, system
    identifier, byte stream (possibly with character encoding information) and/or
    the character stream of an entity.

    Applications will create objects of this class for use in the
    [`XMLReader.parse()`](#xml.sax.xmlreader.XMLReader.parse "xml.sax.xmlreader.XMLReader.parse") method and for returning from
    EntityResolver.resolveEntity.

    An `InputSource` belongs to the application, the [`XMLReader`](#xml.sax.xmlreader.XMLReader "xml.sax.xmlreader.XMLReader") is
    not allowed to modify `InputSource` objects passed to it from the
    application, although it may make copies and modify those.

*class* xml.sax.xmlreader.AttributesImpl(*attrs*)[Â¶](#xml.sax.xmlreader.AttributesImpl "Link to this definition")
:   This is an implementation of the `Attributes` interface (see section
    [The Attributes Interface](#attributes-objects)). This is a dictionary-like object which
    represents the element attributes in a `startElement()` call. In addition
    to the most useful dictionary operations, it supports a number of other
    methods as described by the interface. Objects of this class should be
    instantiated by readers; *attrs* must be a dictionary-like object containing
    a mapping from attribute names to attribute values.

*class* xml.sax.xmlreader.AttributesNSImpl(*attrs*, *qnames*)[Â¶](#xml.sax.xmlreader.AttributesNSImpl "Link to this definition")
:   Namespace-aware variant of [`AttributesImpl`](#xml.sax.xmlreader.AttributesImpl "xml.sax.xmlreader.AttributesImpl"), which will be passed to
    `startElementNS()`. It is derived from `AttributesImpl`, but
    understands attribute names as two-tuples of *namespaceURI* and
    *localname*. In addition, it provides a number of methods expecting qualified
    names as they appear in the original document. This class implements the
    `AttributesNS` interface (see section [The AttributesNS Interface](#attributes-ns-objects)).

## XMLReader Objects[Â¶](#xmlreader-objects "Link to this heading")

The [`XMLReader`](#xml.sax.xmlreader.XMLReader "xml.sax.xmlreader.XMLReader") interface supports the following methods:

XMLReader.parse(*source*)[Â¶](#xml.sax.xmlreader.XMLReader.parse "Link to this definition")
:   Process an input source, producing SAX events. The *source* object can be a
    system identifier (a string identifying the input source â typically a file
    name or a URL), a [`pathlib.Path`](pathlib.html#pathlib.Path "pathlib.Path") or [path-like](../glossary.html#term-path-like-object)
    object, or an [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource") object. When
    `parse()` returns, the input is completely processed, and the parser object
    can be discarded or reset.

    Changed in version 3.5: Added support of character streams.

    Changed in version 3.8: Added support of path-like objects.

XMLReader.getContentHandler()[Â¶](#xml.sax.xmlreader.XMLReader.getContentHandler "Link to this definition")
:   Return the current [`ContentHandler`](xml.sax.handler.html#xml.sax.handler.ContentHandler "xml.sax.handler.ContentHandler").

XMLReader.setContentHandler(*handler*)[Â¶](#xml.sax.xmlreader.XMLReader.setContentHandler "Link to this definition")
:   Set the current [`ContentHandler`](xml.sax.handler.html#xml.sax.handler.ContentHandler "xml.sax.handler.ContentHandler"). If no
    `ContentHandler` is set, content events will be
    discarded.

XMLReader.getDTDHandler()[Â¶](#xml.sax.xmlreader.XMLReader.getDTDHandler "Link to this definition")
:   Return the current [`DTDHandler`](xml.sax.handler.html#xml.sax.handler.DTDHandler "xml.sax.handler.DTDHandler").

XMLReader.setDTDHandler(*handler*)[Â¶](#xml.sax.xmlreader.XMLReader.setDTDHandler "Link to this definition")
:   Set the current [`DTDHandler`](xml.sax.handler.html#xml.sax.handler.DTDHandler "xml.sax.handler.DTDHandler"). If no
    `DTDHandler` is set, DTD
    events will be discarded.

XMLReader.getEntityResolver()[Â¶](#xml.sax.xmlreader.XMLReader.getEntityResolver "Link to this definition")
:   Return the current [`EntityResolver`](xml.sax.handler.html#xml.sax.handler.EntityResolver "xml.sax.handler.EntityResolver").

XMLReader.setEntityResolver(*handler*)[Â¶](#xml.sax.xmlreader.XMLReader.setEntityResolver "Link to this definition")
:   Set the current [`EntityResolver`](xml.sax.handler.html#xml.sax.handler.EntityResolver "xml.sax.handler.EntityResolver"). If no
    `EntityResolver` is set,
    attempts to resolve an external entity will result in opening the system
    identifier for the entity, and fail if it is not available.

XMLReader.getErrorHandler()[Â¶](#xml.sax.xmlreader.XMLReader.getErrorHandler "Link to this definition")
:   Return the current [`ErrorHandler`](xml.sax.handler.html#xml.sax.handler.ErrorHandler "xml.sax.handler.ErrorHandler").

XMLReader.setErrorHandler(*handler*)[Â¶](#xml.sax.xmlreader.XMLReader.setErrorHandler "Link to this definition")
:   Set the current error handler. If no [`ErrorHandler`](xml.sax.handler.html#xml.sax.handler.ErrorHandler "xml.sax.handler.ErrorHandler")
    is set, errors will be raised as exceptions, and warnings will be printed.

XMLReader.setLocale(*locale*)[Â¶](#xml.sax.xmlreader.XMLReader.setLocale "Link to this definition")
:   Allow an application to set the locale for errors and warnings.

    SAX parsers are not required to provide localization for errors and warnings; if
    they cannot support the requested locale, however, they must raise a SAX
    exception. Applications may request a locale change in the middle of a parse.

XMLReader.getFeature(*featurename*)[Â¶](#xml.sax.xmlreader.XMLReader.getFeature "Link to this definition")
:   Return the current setting for feature *featurename*. If the feature is not
    recognized, `SAXNotRecognizedException` is raised. The well-known
    featurenames are listed in the module [`xml.sax.handler`](xml.sax.handler.html#module-xml.sax.handler "xml.sax.handler: Base classes for SAX event handlers.").

XMLReader.setFeature(*featurename*, *value*)[Â¶](#xml.sax.xmlreader.XMLReader.setFeature "Link to this definition")
:   Set the *featurename* to *value*. If the feature is not recognized,
    `SAXNotRecognizedException` is raised. If the feature or its setting is not
    supported by the parser, *SAXNotSupportedException* is raised.

XMLReader.getProperty(*propertyname*)[Â¶](#xml.sax.xmlreader.XMLReader.getProperty "Link to this definition")
:   Return the current setting for property *propertyname*. If the property is not
    recognized, a `SAXNotRecognizedException` is raised. The well-known
    propertynames are listed in the module [`xml.sax.handler`](xml.sax.handler.html#module-xml.sax.handler "xml.sax.handler: Base classes for SAX event handlers.").

XMLReader.setProperty(*propertyname*, *value*)[Â¶](#xml.sax.xmlreader.XMLReader.setProperty "Link to this definition")
:   Set the *propertyname* to *value*. If the property is not recognized,
    `SAXNotRecognizedException` is raised. If the property or its setting is
    not supported by the parser, *SAXNotSupportedException* is raised.

## IncrementalParser Objects[Â¶](#incrementalparser-objects "Link to this heading")

Instances of [`IncrementalParser`](#xml.sax.xmlreader.IncrementalParser "xml.sax.xmlreader.IncrementalParser") offer the following additional methods:

IncrementalParser.feed(*data*)[Â¶](#xml.sax.xmlreader.IncrementalParser.feed "Link to this definition")
:   Process a chunk of *data*.

IncrementalParser.close()[Â¶](#xml.sax.xmlreader.IncrementalParser.close "Link to this definition")
:   Assume the end of the document. That will check well-formedness conditions that
    can be checked only at the end, invoke handlers, and may clean up resources
    allocated during parsing.

IncrementalParser.reset()[Â¶](#xml.sax.xmlreader.IncrementalParser.reset "Link to this definition")
:   This method is called after close has been called to reset the parser so that it
    is ready to parse new documents. The results of calling parse or feed after
    close without calling reset are undefined.

## Locator Objects[Â¶](#locator-objects "Link to this heading")

Instances of [`Locator`](#xml.sax.xmlreader.Locator "xml.sax.xmlreader.Locator") provide these methods:

Locator.getColumnNumber()[Â¶](#xml.sax.xmlreader.Locator.getColumnNumber "Link to this definition")
:   Return the column number where the current event begins.

Locator.getLineNumber()[Â¶](#xml.sax.xmlreader.Locator.getLineNumber "Link to this definition")
:   Return the line number where the current event begins.

Locator.getPublicId()[Â¶](#xml.sax.xmlreader.Locator.getPublicId "Link to this definition")
:   Return the public identifier for the current event.

Locator.getSystemId()[Â¶](#xml.sax.xmlreader.Locator.getSystemId "Link to this definition")
:   Return the system identifier for the current event.

## InputSource Objects[Â¶](#inputsource-objects "Link to this heading")

InputSource.setPublicId(*id*)[Â¶](#xml.sax.xmlreader.InputSource.setPublicId "Link to this definition")
:   Sets the public identifier of this [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource").

InputSource.getPublicId()[Â¶](#xml.sax.xmlreader.InputSource.getPublicId "Link to this definition")
:   Returns the public identifier of this [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource").

InputSource.setSystemId(*id*)[Â¶](#xml.sax.xmlreader.InputSource.setSystemId "Link to this definition")
:   Sets the system identifier of this [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource").

InputSource.getSystemId()[Â¶](#xml.sax.xmlreader.InputSource.getSystemId "Link to this definition")
:   Returns the system identifier of this [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource").

InputSource.setEncoding(*encoding*)[Â¶](#xml.sax.xmlreader.InputSource.setEncoding "Link to this definition")
:   Sets the character encoding of this [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource").

    The encoding must be a string acceptable for an XML encoding declaration (see
    section 4.3.3 of the XML recommendation).

    The encoding attribute of the [`InputSource`](#xml.sax.xmlreader.InputSource "xml.sax.xmlreader.InputSource") is ignored if the
    `InputSource` also contains a character stream.

InputSource.getEncoding()[Â¶](#xml.sax.xmlreader.InputSource.getEncoding "Link to this definition")
:   Get the character encoding of this InputSource.

InputSource.setByteStream(*bytefile*)[Â¶](#xml.sax.xmlreader.InputSource.setByteStream "Link to this definition")
:   Set the byte stream (a [binary file](../glossary.html#term-binary-file)) for this input source.

    The SAX parser will ignore this if there is also a character stream specified,
    but it will use a byte stream in preference to opening a URI connection itself.

    If the application knows the character encoding of the byte stream, it should
    set it with the setEncoding method.

InputSource.getByteStream()[Â¶](#xml.sax.xmlreader.InputSource.getByteStream "Link to this definition")
:   Get the byte stream for this input source.

    The getEncoding method will return the character encoding for this byte stream,
    or `None` if unknown.

InputSource.setCharacterStream(*charfile*)[Â¶](#xml.sax.xmlreader.InputSource.setCharacterStream "Link to this definition")
:   Set the character stream (a [text file](../glossary.html#term-text-file)) for this input source.

    If there is a character stream specified, the SAX parser will ignore any byte
    stream and will not attempt to open a URI connection to the system identifier.

InputSource.getCharacterStream()[Â¶](#xml.sax.xmlreader.InputSource.getCharacterStream "Link to this definition")
:   Get the character stream for this input source.

## The `Attributes` Interface[Â¶](#the-attributes-interface "Link to this heading")

`Attributes` objects implement a portion of the [mapping protocol](../glossary.html#term-mapping), including the methods `copy()`,
`get()`, [`__contains__()`](../reference/datamodel.html#object.__contains__ "object.__contains__"),
`items()`, `keys()`,
and `values()`. The following methods
are also provided:

Attributes.getLength()[Â¶](#xml.sax.xmlreader.Attributes.getLength "Link to this definition")
:   Return the number of attributes.

Attributes.getNames()[Â¶](#xml.sax.xmlreader.Attributes.getNames "Link to this definition")
:   Return the names of the attributes.

Attributes.getType(*name*)[Â¶](#xml.sax.xmlreader.Attributes.getType "Link to this definition")
:   Returns the type of the attribute *name*, which is normally `'CDATA'`.

Attributes.getValue(*name*)[Â¶](#xml.sax.xmlreader.Attributes.getValue "Link to this definition")
:   Return the value of attribute *name*.

## The `AttributesNS` Interface[Â¶](#the-attributesns-interface "Link to this heading")

This interface is a subtype of the `Attributes` interface (see section
[The Attributes Interface](#attributes-objects)). All methods supported by that interface are also
available on `AttributesNS` objects.

The following methods are also available:

AttributesNS.getValueByQName(*name*)[Â¶](#xml.sax.xmlreader.AttributesNS.getValueByQName "Link to this definition")
:   Return the value for a qualified name.

AttributesNS.getNameByQName(*name*)[Â¶](#xml.sax.xmlreader.AttributesNS.getNameByQName "Link to this definition")
:   Return the `(namespace, localname)` pair for a qualified *name*.

AttributesNS.getQNameByName(*name*)[Â¶](#xml.sax.xmlreader.AttributesNS.getQNameByName "Link to this definition")
:   Return the qualified name for a `(namespace, localname)` pair.

AttributesNS.getQNames()[Â¶](#xml.sax.xmlreader.AttributesNS.getQNames "Link to this definition")
:   Return the qualified names of all attributes.