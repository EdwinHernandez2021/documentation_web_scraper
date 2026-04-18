# Buffer Protocol[Â¶](#buffer-protocol "Link to this heading")

Certain objects available in Python wrap access to an underlying memory
array or *buffer*. Such objects include the built-in [`bytes`](../library/stdtypes.html#bytes "bytes") and
[`bytearray`](../library/stdtypes.html#bytearray "bytearray"), and some extension types like [`array.array`](../library/array.html#array.array "array.array").
Third-party libraries may define their own types for special purposes, such
as image processing or numeric analysis.

While each of these types have their own semantics, they share the common
characteristic of being backed by a possibly large memory buffer. It is
then desirable, in some situations, to access that buffer directly and
without intermediate copying.

Python provides such a facility at the C and Python level in the form of the
[buffer protocol](#bufferobjects). This protocol has two sides:

* on the producer side, a type can export a âbuffer interfaceâ which allows
  objects of that type to expose information about their underlying buffer.
  This interface is described in the section [Buffer Object Structures](typeobj.html#buffer-structs); for
  Python see [Emulating buffer types](../reference/datamodel.html#python-buffer-protocol).
* on the consumer side, several means are available to obtain a pointer to
  the raw underlying data of an object (for example a method parameter). For
  Python see [`memoryview`](../library/stdtypes.html#memoryview "memoryview").

Simple objects such as [`bytes`](../library/stdtypes.html#bytes "bytes") and [`bytearray`](../library/stdtypes.html#bytearray "bytearray") expose their
underlying buffer in byte-oriented form. Other forms are possible; for example,
the elements exposed by an [`array.array`](../library/array.html#array.array "array.array") can be multi-byte values.

An example consumer of the buffer interface is the [`write()`](../library/io.html#io.BufferedIOBase.write "io.BufferedIOBase.write")
method of file objects: any object that can export a series of bytes through
the buffer interface can be written to a file. While `write()` only
needs read-only access to the internal contents of the object passed to it,
other methods such as [`readinto()`](../library/io.html#io.BufferedIOBase.readinto "io.BufferedIOBase.readinto") need write access
to the contents of their argument. The buffer interface allows objects to
selectively allow or reject exporting of read-write and read-only buffers.

There are two ways for a consumer of the buffer interface to acquire a buffer
over a target object:

* call [`PyObject_GetBuffer()`](#c.PyObject_GetBuffer "PyObject_GetBuffer") with the right parameters;
* call [`PyArg_ParseTuple()`](arg.html#c.PyArg_ParseTuple "PyArg_ParseTuple") (or one of its siblings) with one of the
  `y*`, `w*` or `s*` [format codes](arg.html#arg-parsing).

In both cases, [`PyBuffer_Release()`](#c.PyBuffer_Release "PyBuffer_Release") must be called when the buffer
isnât needed anymore. Failure to do so could lead to various issues such as
resource leaks.

Added in version 3.12: The buffer protocol is now accessible in Python, see
[Emulating buffer types](../reference/datamodel.html#python-buffer-protocol) and [`memoryview`](../library/stdtypes.html#memoryview "memoryview").

## Buffer structure[Â¶](#buffer-structure "Link to this heading")

Buffer structures (or simply âbuffersâ) are useful as a way to expose the
binary data from another object to the Python programmer. They can also be
used as a zero-copy slicing mechanism. Using their ability to reference a
block of memory, it is possible to expose any data to the Python programmer
quite easily. The memory could be a large, constant array in a C extension,
it could be a raw block of memory for manipulation before passing to an
operating system library, or it could be used to pass around structured data
in its native, in-memory format.

Contrary to most data types exposed by the Python interpreter, buffers
are not [`PyObject`](structures.html#c.PyObject "PyObject") pointers but rather simple C structures. This
allows them to be created and copied very simply. When a generic wrapper
around a buffer is needed, a [memoryview](memoryview.html#memoryview-objects) object
can be created.

For short instructions how to write an exporting object, see
[Buffer Object Structures](typeobj.html#buffer-structs). For obtaining
a buffer, see [`PyObject_GetBuffer()`](#c.PyObject_GetBuffer "PyObject_GetBuffer").

type Py\_buffer[Â¶](#c.Py_buffer "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) (including all members) since version 3.11.*

    void \*buf[Â¶](#c.Py_buffer.buf "Link to this definition")
    :   A pointer to the start of the logical structure described by the buffer
        fields. This can be any location within the underlying physical memory
        block of the exporter. For example, with negative [`strides`](#c.Py_buffer.strides "Py_buffer.strides")
        the value may point to the end of the memory block.

        For [contiguous](../glossary.html#term-contiguous) arrays, the value points to the beginning of
        the memory block.

    [PyObject](structures.html#c.PyObject "PyObject") \*obj[Â¶](#c.Py_buffer.obj "Link to this definition")
    :   A new reference to the exporting object. The reference is owned by
        the consumer and automatically released
        (i.e. reference count decremented)
        and set to `NULL` by
        [`PyBuffer_Release()`](#c.PyBuffer_Release "PyBuffer_Release"). The field is the equivalent of the return
        value of any standard C-API function.

        As a special case, for *temporary* buffers that are wrapped by
        [`PyMemoryView_FromBuffer()`](memoryview.html#c.PyMemoryView_FromBuffer "PyMemoryView_FromBuffer") or [`PyBuffer_FillInfo()`](#c.PyBuffer_FillInfo "PyBuffer_FillInfo")
        this field is `NULL`. In general, exporting objects MUST NOT
        use this scheme.

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len[Â¶](#c.Py_buffer.len "Link to this definition")
    :   `product(shape) * itemsize`. For contiguous arrays, this is the length
        of the underlying memory block. For non-contiguous arrays, it is the length
        that the logical structure would have if it were copied to a contiguous
        representation.

        Accessing `((char *)buf)[0] up to ((char *)buf)[len-1]` is only valid
        if the buffer has been obtained by a request that guarantees contiguity. In
        most cases such a request will be [`PyBUF_SIMPLE`](#c.PyBUF_SIMPLE "PyBUF_SIMPLE") or [`PyBUF_WRITABLE`](#c.PyBUF_WRITABLE "PyBUF_WRITABLE").

    int readonly[Â¶](#c.Py_buffer.readonly "Link to this definition")
    :   An indicator of whether the buffer is read-only. This field is controlled
        by the [`PyBUF_WRITABLE`](#c.PyBUF_WRITABLE "PyBUF_WRITABLE") flag.

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") itemsize[Â¶](#c.Py_buffer.itemsize "Link to this definition")
    :   Item size in bytes of a single element. Same as the value of [`struct.calcsize()`](../library/struct.html#struct.calcsize "struct.calcsize")
        called on non-`NULL` [`format`](#c.Py_buffer.format "Py_buffer.format") values.

        Important exception: If a consumer requests a buffer without the
        [`PyBUF_FORMAT`](#c.PyBUF_FORMAT "PyBUF_FORMAT") flag, [`format`](#c.Py_buffer.format "Py_buffer.format") will
        be set to `NULL`, but [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize") still has
        the value for the original format.

        If [`shape`](#c.Py_buffer.shape "Py_buffer.shape") is present, the equality
        `product(shape) * itemsize == len` still holds and the consumer
        can use [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize") to navigate the buffer.

        If [`shape`](#c.Py_buffer.shape "Py_buffer.shape") is `NULL` as a result of a [`PyBUF_SIMPLE`](#c.PyBUF_SIMPLE "PyBUF_SIMPLE")
        or a [`PyBUF_WRITABLE`](#c.PyBUF_WRITABLE "PyBUF_WRITABLE") request, the consumer must disregard
        [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize") and assume `itemsize == 1`.

    char \*format[Â¶](#c.Py_buffer.format "Link to this definition")
    :   A *NULL* terminated string in [`struct`](../library/struct.html#module-struct "struct: Interpret bytes as packed binary data.") module style syntax describing
        the contents of a single item. If this is `NULL`, `"B"` (unsigned bytes)
        is assumed.

        This field is controlled by the [`PyBUF_FORMAT`](#c.PyBUF_FORMAT "PyBUF_FORMAT") flag.

    int ndim[Â¶](#c.Py_buffer.ndim "Link to this definition")
    :   The number of dimensions the memory represents as an n-dimensional array.
        If it is `0`, [`buf`](#c.Py_buffer.buf "Py_buffer.buf") points to a single item representing
        a scalar. In this case, [`shape`](#c.Py_buffer.shape "Py_buffer.shape"), [`strides`](#c.Py_buffer.strides "Py_buffer.strides")
        and [`suboffsets`](#c.Py_buffer.suboffsets "Py_buffer.suboffsets") MUST be `NULL`.
        The maximum number of dimensions is given by [`PyBUF_MAX_NDIM`](#c.PyBUF_MAX_NDIM "PyBUF_MAX_NDIM").

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*shape[Â¶](#c.Py_buffer.shape "Link to this definition")
    :   An array of [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") of length [`ndim`](#c.Py_buffer.ndim "Py_buffer.ndim")
        indicating the shape of the memory as an n-dimensional array. Note that
        `shape[0] * ... * shape[ndim-1] * itemsize` MUST be equal to
        [`len`](#c.Py_buffer.len "Py_buffer.len").

        Shape values are restricted to `shape[n] >= 0`. The case
        `shape[n] == 0` requires special attention. See [complex arrays](#complex-arrays)
        for further information.

        The shape array is read-only for the consumer.

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*strides[Â¶](#c.Py_buffer.strides "Link to this definition")
    :   An array of [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") of length [`ndim`](#c.Py_buffer.ndim "Py_buffer.ndim")
        giving the number of bytes to skip to get to a new element in each
        dimension.

        Stride values can be any integer. For regular arrays, strides are
        usually positive, but a consumer MUST be able to handle the case
        `strides[n] <= 0`. See [complex arrays](#complex-arrays) for further information.

        The strides array is read-only for the consumer.

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*suboffsets[Â¶](#c.Py_buffer.suboffsets "Link to this definition")
    :   An array of [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") of length [`ndim`](#c.Py_buffer.ndim "Py_buffer.ndim").
        If `suboffsets[n] >= 0`, the values stored along the nth dimension are
        pointers and the suboffset value dictates how many bytes to add to each
        pointer after de-referencing. A suboffset value that is negative
        indicates that no de-referencing should occur (striding in a contiguous
        memory block).

        If all suboffsets are negative (i.e. no de-referencing is needed), then
        this field must be `NULL` (the default value).

        This type of array representation is used by the Python Imaging Library
        (PIL). See [complex arrays](#complex-arrays) for further information how to access elements
        of such an array.

        The suboffsets array is read-only for the consumer.

    void \*internal[Â¶](#c.Py_buffer.internal "Link to this definition")
    :   This is for use internally by the exporting object. For example, this
        might be re-cast as an integer by the exporter and used to store flags
        about whether or not the shape, strides, and suboffsets arrays must be
        freed when the buffer is released. The consumer MUST NOT alter this
        value.

Constants:

PyBUF\_MAX\_NDIM[Â¶](#c.PyBUF_MAX_NDIM "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    The maximum number of dimensions the memory represents.
    Exporters MUST respect this limit, consumers of multi-dimensional
    buffers SHOULD be able to handle up to `PyBUF_MAX_NDIM` dimensions.
    Currently set to 64.

## Buffer request types[Â¶](#buffer-request-types "Link to this heading")

Buffers are usually obtained by sending a buffer request to an exporting
object via [`PyObject_GetBuffer()`](#c.PyObject_GetBuffer "PyObject_GetBuffer"). Since the complexity of the logical
structure of the memory can vary drastically, the consumer uses the *flags*
argument to specify the exact buffer type it can handle.

All [`Py_buffer`](#c.Py_buffer "Py_buffer") fields are unambiguously defined by the request
type.

### request-independent fields[Â¶](#request-independent-fields "Link to this heading")

The following fields are not influenced by *flags* and must always be filled in
with the correct values: [`obj`](#c.Py_buffer.obj "Py_buffer.obj"), [`buf`](#c.Py_buffer.buf "Py_buffer.buf"),
[`len`](#c.Py_buffer.len "Py_buffer.len"), [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize"), [`ndim`](#c.Py_buffer.ndim "Py_buffer.ndim").

### readonly, format[Â¶](#readonly-format "Link to this heading")

> PyBUF\_WRITABLE[Â¶](#c.PyBUF_WRITABLE "Link to this definition")
> :   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*
>
>     Controls the [`readonly`](#c.Py_buffer.readonly "Py_buffer.readonly") field. If set, the exporter
>     MUST provide a writable buffer or else report failure. Otherwise, the
>     exporter MAY provide either a read-only or writable buffer, but the choice
>     MUST be consistent for all consumers. For example, [PyBUF\_SIMPLE](#c.PyBUF_SIMPLE "PyBUF_SIMPLE") | [PyBUF\_WRITABLE](#c.PyBUF_WRITABLE "PyBUF_WRITABLE")
>     can be used to request a simple writable buffer.
>
> PyBUF\_WRITEABLE[Â¶](#c.PyBUF_WRITEABLE "Link to this definition")
> :   This is a [soft deprecated](../glossary.html#term-soft-deprecated) alias to [`PyBUF_WRITABLE`](#c.PyBUF_WRITABLE "PyBUF_WRITABLE").
>
> PyBUF\_FORMAT[Â¶](#c.PyBUF_FORMAT "Link to this definition")
> :   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*
>
>     Controls the [`format`](#c.Py_buffer.format "Py_buffer.format") field. If set, this field MUST
>     be filled in correctly. Otherwise, this field MUST be `NULL`.

[`PyBUF_WRITABLE`](#c.PyBUF_WRITABLE "PyBUF_WRITABLE") can be |âd to any of the flags in the next section.
Since [`PyBUF_SIMPLE`](#c.PyBUF_SIMPLE "PyBUF_SIMPLE") is defined as 0, `PyBUF_WRITABLE`
can be used as a stand-alone flag to request a simple writable buffer.

[`PyBUF_FORMAT`](#c.PyBUF_FORMAT "PyBUF_FORMAT") must be |âd to any of the flags except [`PyBUF_SIMPLE`](#c.PyBUF_SIMPLE "PyBUF_SIMPLE"), because
the latter already implies format `B` (unsigned bytes). `PyBUF_FORMAT` cannot be
used on its own.

### shape, strides, suboffsets[Â¶](#shape-strides-suboffsets "Link to this heading")

The flags that control the logical structure of the memory are listed
in decreasing order of complexity. Note that each flag contains all bits
of the flags below it.

| Request | shape | strides | suboffsets |
| --- | --- | --- | --- |
| PyBUF\_INDIRECT[Â¶](#c.PyBUF_INDIRECT "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | if needed |
| PyBUF\_STRIDES[Â¶](#c.PyBUF_STRIDES "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL |
| PyBUF\_ND[Â¶](#c.PyBUF_ND "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | NULL | NULL |
| PyBUF\_SIMPLE[Â¶](#c.PyBUF_SIMPLE "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | NULL | NULL | NULL |

### contiguity requests[Â¶](#contiguity-requests "Link to this heading")

C or Fortran [contiguity](../glossary.html#term-contiguous) can be explicitly requested,
with and without stride information. Without stride information, the buffer
must be C-contiguous.

| Request | shape | strides | suboffsets | contig |
| --- | --- | --- | --- | --- |
| PyBUF\_C\_CONTIGUOUS[Â¶](#c.PyBUF_C_CONTIGUOUS "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | C |
| PyBUF\_F\_CONTIGUOUS[Â¶](#c.PyBUF_F_CONTIGUOUS "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | F |
| PyBUF\_ANY\_CONTIGUOUS[Â¶](#c.PyBUF_ANY_CONTIGUOUS "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | C or F |
| [`PyBUF_ND`](#c.PyBUF_ND "PyBUF_ND") | yes | NULL | NULL | C |

### compound requests[Â¶](#compound-requests "Link to this heading")

All possible requests are fully defined by some combination of the flags in
the previous section. For convenience, the buffer protocol provides frequently
used combinations as single flags.

In the following table *U* stands for undefined contiguity. The consumer would
have to call [`PyBuffer_IsContiguous()`](#c.PyBuffer_IsContiguous "PyBuffer_IsContiguous") to determine contiguity.

| Request | shape | strides | suboffsets | contig | readonly | format |
| --- | --- | --- | --- | --- | --- | --- |
| PyBUF\_FULL[Â¶](#c.PyBUF_FULL "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | if needed | U | 0 | yes |
| PyBUF\_FULL\_RO[Â¶](#c.PyBUF_FULL_RO "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | if needed | U | 1 or 0 | yes |
| PyBUF\_RECORDS[Â¶](#c.PyBUF_RECORDS "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | U | 0 | yes |
| PyBUF\_RECORDS\_RO[Â¶](#c.PyBUF_RECORDS_RO "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | U | 1 or 0 | yes |
| PyBUF\_STRIDED[Â¶](#c.PyBUF_STRIDED "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | U | 0 | NULL |
| PyBUF\_STRIDED\_RO[Â¶](#c.PyBUF_STRIDED_RO "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | yes | NULL | U | 1 or 0 | NULL |
| PyBUF\_CONTIG[Â¶](#c.PyBUF_CONTIG "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | NULL | NULL | C | 0 | NULL |
| PyBUF\_CONTIG\_RO[Â¶](#c.PyBUF_CONTIG_RO "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.11.* | yes | NULL | NULL | C | 1 or 0 | NULL |

## Complex arrays[Â¶](#complex-arrays "Link to this heading")

### NumPy-style: shape and strides[Â¶](#numpy-style-shape-and-strides "Link to this heading")

The logical structure of NumPy-style arrays is defined by [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize"),
[`ndim`](#c.Py_buffer.ndim "Py_buffer.ndim"), [`shape`](#c.Py_buffer.shape "Py_buffer.shape") and [`strides`](#c.Py_buffer.strides "Py_buffer.strides").

If `ndim == 0`, the memory location pointed to by [`buf`](#c.Py_buffer.buf "Py_buffer.buf") is
interpreted as a scalar of size [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize"). In that case,
both [`shape`](#c.Py_buffer.shape "Py_buffer.shape") and [`strides`](#c.Py_buffer.strides "Py_buffer.strides") are `NULL`.

If [`strides`](#c.Py_buffer.strides "Py_buffer.strides") is `NULL`, the array is interpreted as
a standard n-dimensional C-array. Otherwise, the consumer must access an
n-dimensional array as follows:

```
ptr = (char *)buf + indices[0] * strides[0] + ... + indices[n-1] * strides[n-1];
item = *((typeof(item) *)ptr);
```

As noted above, [`buf`](#c.Py_buffer.buf "Py_buffer.buf") can point to any location within
the actual memory block. An exporter can check the validity of a buffer with
this function:

```
def verify_structure(memlen, itemsize, ndim, shape, strides, offset):
    """Verify that the parameters represent a valid array within
       the bounds of the allocated memory:
           char *mem: start of the physical memory block
           memlen: length of the physical memory block
           offset: (char *)buf - mem
    """
    if offset % itemsize:
        return False
    if offset < 0 or offset+itemsize > memlen:
        return False
    if any(v % itemsize for v in strides):
        return False

    if ndim <= 0:
        return ndim == 0 and not shape and not strides
    if 0 in shape:
        return True

    imin = sum(strides[j]*(shape[j]-1) for j in range(ndim)
               if strides[j] <= 0)
    imax = sum(strides[j]*(shape[j]-1) for j in range(ndim)
               if strides[j] > 0)

    return 0 <= offset+imin and offset+imax+itemsize <= memlen
```

### PIL-style: shape, strides and suboffsets[Â¶](#pil-style-shape-strides-and-suboffsets "Link to this heading")

In addition to the regular items, PIL-style arrays can contain pointers
that must be followed in order to get to the next element in a dimension.
For example, the regular three-dimensional C-array `char v[2][2][3]` can
also be viewed as an array of 2 pointers to 2 two-dimensional arrays:
`char (*v[2])[2][3]`. In suboffsets representation, those two pointers
can be embedded at the start of [`buf`](#c.Py_buffer.buf "Py_buffer.buf"), pointing
to two `char x[2][3]` arrays that can be located anywhere in memory.

Here is a function that returns a pointer to the element in an N-D array
pointed to by an N-dimensional index when there are both non-`NULL` strides
and suboffsets:

```
void *get_item_pointer(int ndim, void *buf, Py_ssize_t *strides,
                       Py_ssize_t *suboffsets, Py_ssize_t *indices) {
    char *pointer = (char*)buf;
    int i;
    for (i = 0; i < ndim; i++) {
        pointer += strides[i] * indices[i];
        if (suboffsets[i] >=0 ) {
            pointer = *((char**)pointer) + suboffsets[i];
        }
    }
    return (void*)pointer;
}
```

## Buffer-related functions[Â¶](#buffer-related-functions "Link to this heading")

int PyObject\_CheckBuffer([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyObject_CheckBuffer "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Return `1` if *obj* supports the buffer interface otherwise `0`. When `1` is
    returned, it doesnât guarantee that [`PyObject_GetBuffer()`](#c.PyObject_GetBuffer "PyObject_GetBuffer") will
    succeed. This function always succeeds.

int PyObject\_GetBuffer([PyObject](structures.html#c.PyObject "PyObject") \*exporter, [Py\_buffer](#c.Py_buffer "Py_buffer") \*view, int flags)[Â¶](#c.PyObject_GetBuffer "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Send a request to *exporter* to fill in *view* as specified by *flags*.
    If the exporter cannot provide a buffer of the exact type, it MUST raise
    [`BufferError`](../library/exceptions.html#BufferError "BufferError"), set `view->obj` to `NULL` and
    return `-1`.

    On success, fill in *view*, set `view->obj` to a new reference
    to *exporter* and return 0. In the case of chained buffer providers
    that redirect requests to a single object, `view->obj` MAY
    refer to this object instead of *exporter* (See [Buffer Object Structures](typeobj.html#buffer-structs)).

    Successful calls to [`PyObject_GetBuffer()`](#c.PyObject_GetBuffer "PyObject_GetBuffer") must be paired with calls
    to [`PyBuffer_Release()`](#c.PyBuffer_Release "PyBuffer_Release"), similar to `malloc()` and `free()`.
    Thus, after the consumer is done with the buffer, `PyBuffer_Release()`
    must be called exactly once.

void PyBuffer\_Release([Py\_buffer](#c.Py_buffer "Py_buffer") \*view)[Â¶](#c.PyBuffer_Release "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Release the buffer *view* and release the [strong reference](../glossary.html#term-strong-reference)
    (i.e. decrement the reference count) to the viewâs supporting object,
    `view->obj`. This function MUST be called when the buffer
    is no longer being used, otherwise reference leaks may occur.

    It is an error to call this function on a buffer that was not obtained via
    [`PyObject_GetBuffer()`](#c.PyObject_GetBuffer "PyObject_GetBuffer").

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyBuffer\_SizeFromFormat(const char \*format)[Â¶](#c.PyBuffer_SizeFromFormat "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Return the implied [`itemsize`](#c.Py_buffer.itemsize "Py_buffer.itemsize") from [`format`](#c.Py_buffer.format "Py_buffer.format").
    On error, raise an exception and return -1.

    Added in version 3.9.

int PyBuffer\_IsContiguous(const [Py\_buffer](#c.Py_buffer "Py_buffer") \*view, char order)[Â¶](#c.PyBuffer_IsContiguous "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Return `1` if the memory defined by the *view* is C-style (*order* is
    `'C'`) or Fortran-style (*order* is `'F'`) [contiguous](../glossary.html#term-contiguous) or either one
    (*order* is `'A'`). Return `0` otherwise. This function always succeeds.

void \*PyBuffer\_GetPointer(const [Py\_buffer](#c.Py_buffer "Py_buffer") \*view, const [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*indices)[Â¶](#c.PyBuffer_GetPointer "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Get the memory area pointed to by the *indices* inside the given *view*.
    *indices* must point to an array of `view->ndim` indices.

int PyBuffer\_FromContiguous(const [Py\_buffer](#c.Py_buffer "Py_buffer") \*view, const void \*buf, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len, char fort)[Â¶](#c.PyBuffer_FromContiguous "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Copy contiguous *len* bytes from *buf* to *view*.
    *fort* can be `'C'` or `'F'` (for C-style or Fortran-style ordering).
    `0` is returned on success, `-1` on error.

int PyBuffer\_ToContiguous(void \*buf, const [Py\_buffer](#c.Py_buffer "Py_buffer") \*src, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len, char order)[Â¶](#c.PyBuffer_ToContiguous "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Copy *len* bytes from *src* to its contiguous representation in *buf*.
    *order* can be `'C'` or `'F'` or `'A'` (for C-style or Fortran-style
    ordering or either one). `0` is returned on success, `-1` on error.

    This function fails if *len* != *src->len*.

int PyObject\_CopyData([PyObject](structures.html#c.PyObject "PyObject") \*dest, [PyObject](structures.html#c.PyObject "PyObject") \*src)[Â¶](#c.PyObject_CopyData "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Copy data from *src* to *dest* buffer. Can convert between C-style and
    or Fortran-style buffers.

    `0` is returned on success, `-1` on error.

void PyBuffer\_FillContiguousStrides(int ndims, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*shape, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*strides, int itemsize, char order)[Â¶](#c.PyBuffer_FillContiguousStrides "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Fill the *strides* array with byte-strides of a [contiguous](../glossary.html#term-contiguous) (C-style if
    *order* is `'C'` or Fortran-style if *order* is `'F'`) array of the
    given shape with the given number of bytes per element.

int PyBuffer\_FillInfo([Py\_buffer](#c.Py_buffer "Py_buffer") \*view, [PyObject](structures.html#c.PyObject "PyObject") \*exporter, void \*buf, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len, int readonly, int flags)[Â¶](#c.PyBuffer_FillInfo "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Handle buffer requests for an exporter that wants to expose *buf* of size *len*
    with writability set according to *readonly*. *buf* is interpreted as a sequence
    of unsigned bytes.

    The *flags* argument indicates the request type. This function always fills in
    *view* as specified by flags, unless *buf* has been designated as read-only
    and [`PyBUF_WRITABLE`](#c.PyBUF_WRITABLE "PyBUF_WRITABLE") is set in *flags*.

    On success, set `view->obj` to a new reference to *exporter* and
    return 0. Otherwise, raise [`BufferError`](../library/exceptions.html#BufferError "BufferError"), set
    `view->obj` to `NULL` and return `-1`;

    If this function is used as part of a [getbufferproc](typeobj.html#buffer-structs),
    *exporter* MUST be set to the exporting object and *flags* must be passed
    unmodified. Otherwise, *exporter* MUST be `NULL`.