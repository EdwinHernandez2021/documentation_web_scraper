# Concrete Objects Layer[Â¶](#concrete-objects-layer "Link to this heading")

The functions in this chapter are specific to certain Python object types.
Passing them an object of the wrong type is not a good idea; if you receive an
object from a Python program and you are not sure that it has the right type,
you must perform a type check first; for example, to check that an object is a
dictionary, use [`PyDict_Check()`](dict.html#c.PyDict_Check "PyDict_Check"). The chapter is structured like the
âfamily treeâ of Python object types.

Warning

While the functions described in this chapter carefully check the type of the
objects which are passed in, many of them do not check for `NULL` being passed
instead of a valid object. Allowing `NULL` to be passed in can cause memory
access violations and immediate termination of the interpreter.

## Fundamental Objects[Â¶](#fundamental-objects "Link to this heading")

This section describes Python type objects and the singleton object `None`.

* [Type Objects](type.html)
  + [Creating Heap-Allocated Types](type.html#creating-heap-allocated-types)
* [The `None` Object](none.html)

## Numeric Objects[Â¶](#numeric-objects "Link to this heading")

* [Integer Objects](long.html)
  + [Export API](long.html#export-api)
  + [PyLongWriter API](long.html#pylongwriter-api)
  + [Deprecated API](long.html#deprecated-api)
* [Boolean Objects](bool.html)
* [Floating-Point Objects](float.html)
  + [Pack and Unpack functions](float.html#pack-and-unpack-functions)
    - [Pack functions](float.html#pack-functions)
    - [Unpack functions](float.html#unpack-functions)
* [Complex Number Objects](complex.html)
  + [Complex Numbers as C Structures](complex.html#complex-numbers-as-c-structures)
  + [Complex Numbers as Python Objects](complex.html#complex-numbers-as-python-objects)

## Sequence Objects[Â¶](#sequence-objects "Link to this heading")

Generic operations on sequence objects were discussed in the previous chapter;
this section deals with the specific kinds of sequence objects that are
intrinsic to the Python language.

* [Bytes Objects](bytes.html)
* [Byte Array Objects](bytearray.html)
  + [Type check macros](bytearray.html#type-check-macros)
  + [Direct API functions](bytearray.html#direct-api-functions)
  + [Macros](bytearray.html#macros)
* [Unicode Objects and Codecs](unicode.html)
  + [Unicode Objects](unicode.html#unicode-objects)
    - [Unicode Type](unicode.html#unicode-type)
    - [Unicode Character Properties](unicode.html#unicode-character-properties)
    - [Creating and accessing Unicode strings](unicode.html#creating-and-accessing-unicode-strings)
    - [Locale Encoding](unicode.html#locale-encoding)
    - [File System Encoding](unicode.html#file-system-encoding)
    - [wchar\_t Support](unicode.html#wchar-t-support)
  + [Built-in Codecs](unicode.html#built-in-codecs)
    - [Generic Codecs](unicode.html#generic-codecs)
    - [UTF-8 Codecs](unicode.html#utf-8-codecs)
    - [UTF-32 Codecs](unicode.html#utf-32-codecs)
    - [UTF-16 Codecs](unicode.html#utf-16-codecs)
    - [UTF-7 Codecs](unicode.html#utf-7-codecs)
    - [Unicode-Escape Codecs](unicode.html#unicode-escape-codecs)
    - [Raw-Unicode-Escape Codecs](unicode.html#raw-unicode-escape-codecs)
    - [Latin-1 Codecs](unicode.html#latin-1-codecs)
    - [ASCII Codecs](unicode.html#ascii-codecs)
    - [Character Map Codecs](unicode.html#character-map-codecs)
    - [MBCS codecs for Windows](unicode.html#mbcs-codecs-for-windows)
  + [Methods and Slot Functions](unicode.html#methods-and-slot-functions)
  + [PyUnicodeWriter](unicode.html#pyunicodewriter)
  + [Deprecated API](unicode.html#deprecated-api)
* [Tuple Objects](tuple.html)
* [Struct Sequence Objects](tuple.html#struct-sequence-objects)
* [List Objects](list.html)

## Container Objects[Â¶](#container-objects "Link to this heading")

* [Dictionary Objects](dict.html)
  + [Dictionary View Objects](dict.html#dictionary-view-objects)
  + [Ordered Dictionaries](dict.html#ordered-dictionaries)
* [Set Objects](set.html)
  + [Deprecated API](set.html#deprecated-api)

## Function Objects[Â¶](#function-objects "Link to this heading")

* [Function Objects](function.html)
* [Instance Method Objects](method.html)
* [Method Objects](method.html#method-objects)
* [Cell Objects](cell.html)
* [Code Objects](code.html)
* [Code Object Flags](code.html#code-object-flags)
* [Extra information](code.html#extra-information)

## Other Objects[Â¶](#other-objects "Link to this heading")

* [File Objects](file.html)
  + [Deprecated API](file.html#deprecated-api)
* [Module Objects](module.html)
* [Module definitions](module.html#module-definitions)
  + [Module slots](module.html#module-slots)
* [Creating extension modules dynamically](module.html#creating-extension-modules-dynamically)
* [Support functions](module.html#support-functions)
  + [Module lookup (single-phase initialization)](module.html#module-lookup-single-phase-initialization)
* [Iterator Objects](iterator.html)
  + [Range Objects](iterator.html#range-objects)
  + [Builtin Iterator Types](iterator.html#builtin-iterator-types)
  + [Other Iterator Objects](iterator.html#other-iterator-objects)
* [Descriptor Objects](descriptor.html)
  + [Built-in descriptors](descriptor.html#built-in-descriptors)
* [Slice Objects](slice.html)
  + [Ellipsis Object](slice.html#ellipsis-object)
* [MemoryView objects](memoryview.html)
* [Pickle buffer objects](picklebuffer.html)
* [Weak Reference Objects](weakref.html)
* [Capsules](capsule.html)
* [Frame Objects](frame.html)
  + [Frame Locals Proxies](frame.html#frame-locals-proxies)
  + [Legacy Local Variable APIs](frame.html#legacy-local-variable-apis)
  + [Internal Frames](frame.html#internal-frames)
* [Generator Objects](gen.html)
  + [Asynchronous Generator Objects](gen.html#asynchronous-generator-objects)
  + [Deprecated API](gen.html#deprecated-api)
* [Coroutine Objects](coro.html)
* [Context Variables Objects](contextvars.html)
* [Objects for Type Hinting](typehints.html)

## C API for extension modules[Â¶](#c-api-for-extension-modules "Link to this heading")

* [Curses C API](curses.html)
* [Internal data](curses.html#internal-data)
* [DateTime Objects](datetime.html)
* [Internal data](datetime.html#internal-data)