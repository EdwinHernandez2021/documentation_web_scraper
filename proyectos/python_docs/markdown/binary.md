# Binary Data Services[Â¶](#binary-data-services "Link to this heading")

The modules described in this chapter provide some basic services operations
for manipulation of binary data. Other operations on binary data, specifically
in relation to file formats and network protocols, are described in the
relevant sections.

Some libraries described under [Text Processing Services](text.html#textservices) also work with either
ASCII-compatible binary formats (for example, [`re`](re.html#module-re "re: Regular expression operations.")) or all binary data
(for example, [`difflib`](difflib.html#module-difflib "difflib: Helpers for computing differences between objects.")).

In addition, see the documentation for Pythonâs built-in binary data types in
[Binary Sequence Types â bytes, bytearray, memoryview](stdtypes.html#binaryseq).

* [`struct` â Interpret bytes as packed binary data](struct.html)
  + [Functions and Exceptions](struct.html#functions-and-exceptions)
  + [Format Strings](struct.html#format-strings)
    - [Byte Order, Size, and Alignment](struct.html#byte-order-size-and-alignment)
    - [Format Characters](struct.html#format-characters)
    - [Examples](struct.html#examples)
  + [Applications](struct.html#applications)
    - [Native Formats](struct.html#native-formats)
    - [Standard Formats](struct.html#standard-formats)
  + [Classes](struct.html#classes)
* [`codecs` â Codec registry and base classes](codecs.html)
  + [Codec Base Classes](codecs.html#codec-base-classes)
    - [Error Handlers](codecs.html#error-handlers)
    - [Stateless Encoding and Decoding](codecs.html#stateless-encoding-and-decoding)
    - [Incremental Encoding and Decoding](codecs.html#incremental-encoding-and-decoding)
      * [IncrementalEncoder Objects](codecs.html#incrementalencoder-objects)
      * [IncrementalDecoder Objects](codecs.html#incrementaldecoder-objects)
    - [Stream Encoding and Decoding](codecs.html#stream-encoding-and-decoding)
      * [StreamWriter Objects](codecs.html#streamwriter-objects)
      * [StreamReader Objects](codecs.html#streamreader-objects)
      * [StreamReaderWriter Objects](codecs.html#streamreaderwriter-objects)
      * [StreamRecoder Objects](codecs.html#streamrecoder-objects)
  + [Encodings and Unicode](codecs.html#encodings-and-unicode)
  + [Standard Encodings](codecs.html#standard-encodings)
  + [Python Specific Encodings](codecs.html#python-specific-encodings)
    - [Text Encodings](codecs.html#text-encodings)
    - [Binary Transforms](codecs.html#binary-transforms)
    - [Standalone Codec Functions](codecs.html#standalone-codec-functions)
    - [Text Transforms](codecs.html#text-transforms)
  + [`encodings` â Encodings package](codecs.html#module-encodings)
  + [`encodings.idna` â Internationalized Domain Names in Applications](codecs.html#module-encodings.idna)
  + [`encodings.mbcs` â Windows ANSI codepage](codecs.html#module-encodings.mbcs)
  + [`encodings.utf_8_sig` â UTF-8 codec with BOM signature](codecs.html#module-encodings.utf_8_sig)