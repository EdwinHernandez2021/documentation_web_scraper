# File Objects[Â¶](#file-objects "Link to this heading")

These APIs are a minimal emulation of the Python 2 C API for built-in file
objects, which used to rely on the buffered I/O (FILE\*) support
from the C standard library. In Python 3, files and streams use the new
[`io`](../library/io.html#module-io "io: Core tools for working with streams.") module, which defines several layers over the low-level unbuffered
I/O of the operating system. The functions described below are
convenience C wrappers over these new APIs, and meant mostly for internal
error reporting in the interpreter; third-party code is advised to access
the `io` APIs instead.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFile\_FromFd(int fd, const char \*name, const char \*mode, int buffering, const char \*encoding, const char \*errors, const char \*newline, int closefd)[Â¶](#c.PyFile_FromFd "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Create a Python file object from the file descriptor of an already
    opened file *fd*. The arguments *name*, *encoding*, *errors* and *newline*
    can be `NULL` to use the defaults; *buffering* can be *-1* to use the
    default. *name* is ignored and kept for backward compatibility. Return
    `NULL` on failure. For a more comprehensive description of the arguments,
    please refer to the [`io.open()`](../library/io.html#io.open "io.open") function documentation.

    Warning

    Since Python streams have their own buffering layer, mixing them with
    OS-level file descriptors can produce various issues (such as unexpected
    ordering of data).

    Changed in version 3.2: Ignore *name* attribute.

int PyObject\_AsFileDescriptor([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyObject_AsFileDescriptor "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the file descriptor associated with *p* as an int. If the
    object is an integer, its value is returned. If not, the
    objectâs [`fileno()`](../library/io.html#io.IOBase.fileno "io.IOBase.fileno") method is called if it exists; the
    method must return an integer, which is returned as the file descriptor
    value. Sets an exception and returns `-1` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFile\_GetLine([PyObject](structures.html#c.PyObject "PyObject") \*p, int n)[Â¶](#c.PyFile_GetLine "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Equivalent to `p.readline([n])`, this function reads one line from the
    object *p*. *p* may be a file object or any object with a
    [`readline()`](../library/io.html#io.IOBase.readline "io.IOBase.readline")
    method. If *n* is `0`, exactly one line is read, regardless of the length of
    the line. If *n* is greater than `0`, no more than *n* bytes will be read
    from the file; a partial line can be returned. In both cases, an empty string
    is returned if the end of the file is reached immediately. If *n* is less than
    `0`, however, one line is read regardless of length, but [`EOFError`](../library/exceptions.html#EOFError "EOFError") is
    raised if the end of the file is reached immediately.

int PyFile\_SetOpenCodeHook([Py\_OpenCodeHookFunction](#c.Py_OpenCodeHookFunction "Py_OpenCodeHookFunction") handler)[Â¶](#c.PyFile_SetOpenCodeHook "Link to this definition")
:   Overrides the normal behavior of [`io.open_code()`](../library/io.html#io.open_code "io.open_code") to pass its parameter
    through the provided handler.

    The *handler* is a function of type:

    typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*Py\_OpenCodeHookFunction)([PyObject](structures.html#c.PyObject "PyObject")\*, void\*)[Â¶](#c.Py_OpenCodeHookFunction "Link to this definition")
    :   Equivalent of [PyObject](structures.html#c.PyObject "PyObject") \*(\*)(PyObject \*path, void \*userData), where *path* is guaranteed to be
        [`PyUnicodeObject`](unicode.html#c.PyUnicodeObject "PyUnicodeObject").

    The *userData* pointer is passed into the hook function. Since hook
    functions may be called from different runtimes, this pointer should not
    refer directly to Python state.

    As this hook is intentionally used during import, avoid importing new modules
    during its execution unless they are known to be frozen or available in
    `sys.modules`.

    Once a hook has been set, it cannot be removed or replaced, and later calls to
    [`PyFile_SetOpenCodeHook()`](#c.PyFile_SetOpenCodeHook "PyFile_SetOpenCodeHook") will fail. On failure, the function returns
    -1 and sets an exception if the interpreter has been initialized.

    This function is safe to call before [`Py_Initialize()`](interp-lifecycle.html#c.Py_Initialize "Py_Initialize").

    Raises an [auditing event](../library/sys.html#auditing) `setopencodehook` with no arguments.

    Added in version 3.8.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFile\_OpenCodeObject([PyObject](structures.html#c.PyObject "PyObject") \*path)[Â¶](#c.PyFile_OpenCodeObject "Link to this definition")
:   Open *path* with the mode `'rb'`. *path* must be a Python [`str`](../library/stdtypes.html#str "str")
    object. The behavior of this function may be overridden by
    [`PyFile_SetOpenCodeHook()`](#c.PyFile_SetOpenCodeHook "PyFile_SetOpenCodeHook") to allow for some preprocessing of the
    text.

    This is analogous to [`io.open_code()`](../library/io.html#io.open_code "io.open_code") in Python.

    On success, this function returns a [strong reference](../glossary.html#term-strong-reference) to a Python
    file object. On failure, this function returns `NULL` with an exception
    set.

    Added in version 3.8.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFile\_OpenCode(const char \*path)[Â¶](#c.PyFile_OpenCode "Link to this definition")
:   Similar to [`PyFile_OpenCodeObject()`](#c.PyFile_OpenCodeObject "PyFile_OpenCodeObject"), but *path* is a
    UTF-8 encoded const char\*.

    Added in version 3.8.

int PyFile\_WriteObject([PyObject](structures.html#c.PyObject "PyObject") \*obj, [PyObject](structures.html#c.PyObject "PyObject") \*p, int flags)[Â¶](#c.PyFile_WriteObject "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Write object *obj* to file object *p*. The only supported flag for *flags* is
    [`Py_PRINT_RAW`](object.html#c.Py_PRINT_RAW "Py_PRINT_RAW"); if given, the [`str()`](../library/stdtypes.html#str "str") of the object is written
    instead of the [`repr()`](../library/functions.html#repr "repr").

    If *obj* is `NULL`, write the string `"<NULL>"`.

    Return `0` on success or `-1` on failure; the
    appropriate exception will be set.

int PyFile\_WriteString(const char \*s, [PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyFile_WriteString "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Write string *s* to file object *p*. Return `0` on success or `-1` on
    failure; the appropriate exception will be set.

## Deprecated API[Â¶](#deprecated-api "Link to this heading")

These are [soft deprecated](../glossary.html#term-soft-deprecated) APIs that were included in Pythonâs C API
by mistake. They are documented solely for completeness; use other
`PyFile*` APIs instead.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFile\_NewStdPrinter(int fd)[Â¶](#c.PyFile_NewStdPrinter "Link to this definition")
:   Use [`PyFile_FromFd()`](#c.PyFile_FromFd "PyFile_FromFd") with defaults (`fd, NULL, "w", -1, NULL, NULL, NULL, 0`) instead.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyStdPrinter\_Type[Â¶](#c.PyStdPrinter_Type "Link to this definition")
:   Type of file-like objects used internally at Python startup when [`io`](../library/io.html#module-io "io: Core tools for working with streams.") is
    not yet available.
    Use Python [`open()`](../library/functions.html#open "open") or [`PyFile_FromFd()`](#c.PyFile_FromFd "PyFile_FromFd") to create file objects instead.