# [Extending/Embedding FAQ](#id2)[Â¶](#extending-embedding-faq "Link to this heading")

Contents

* [Extending/Embedding FAQ](#extending-embedding-faq)

  + [Can I create my own functions in C?](#can-i-create-my-own-functions-in-c)
  + [Can I create my own functions in C++?](#id1)
  + [Writing C is hard; are there any alternatives?](#writing-c-is-hard-are-there-any-alternatives)
  + [How can I execute arbitrary Python statements from C?](#how-can-i-execute-arbitrary-python-statements-from-c)
  + [How can I evaluate an arbitrary Python expression from C?](#how-can-i-evaluate-an-arbitrary-python-expression-from-c)
  + [How do I extract C values from a Python object?](#how-do-i-extract-c-values-from-a-python-object)
  + [How do I use Py\_BuildValue() to create a tuple of arbitrary length?](#how-do-i-use-py-buildvalue-to-create-a-tuple-of-arbitrary-length)
  + [How do I call an objectâs method from C?](#how-do-i-call-an-object-s-method-from-c)
  + [How do I catch the output from PyErr\_Print() (or anything that prints to stdout/stderr)?](#how-do-i-catch-the-output-from-pyerr-print-or-anything-that-prints-to-stdout-stderr)
  + [How do I access a module written in Python from C?](#how-do-i-access-a-module-written-in-python-from-c)
  + [How do I interface to C++ objects from Python?](#how-do-i-interface-to-c-objects-from-python)
  + [I added a module using the Setup file and the make fails; why?](#i-added-a-module-using-the-setup-file-and-the-make-fails-why)
  + [How do I debug an extension?](#how-do-i-debug-an-extension)
  + [I want to compile a Python module on my Linux system, but some files are missing. Why?](#i-want-to-compile-a-python-module-on-my-linux-system-but-some-files-are-missing-why)
  + [How do I tell âincomplete inputâ from âinvalid inputâ?](#how-do-i-tell-incomplete-input-from-invalid-input)
  + [How do I find undefined g++ symbols \_\_builtin\_new or \_\_pure\_virtual?](#how-do-i-find-undefined-g-symbols-builtin-new-or-pure-virtual)
  + [Can I create an object class with some methods implemented in C and others in Python (e.g. through inheritance)?](#can-i-create-an-object-class-with-some-methods-implemented-in-c-and-others-in-python-e-g-through-inheritance)

## [Can I create my own functions in C?](#id3)[Â¶](#can-i-create-my-own-functions-in-c "Link to this heading")

Yes, you can create built-in modules containing functions, variables, exceptions
and even new types in C. This is explained in the document
[Extending and Embedding the Python Interpreter](../extending/index.html#extending-index).

Most intermediate or advanced Python books will also cover this topic.

## [Can I create my own functions in C++?](#id4)[Â¶](#id1 "Link to this heading")

Yes, using the C compatibility features found in C++. Place `extern "C" {
... }` around the Python include files and put `extern "C"` before each
function that is going to be called by the Python interpreter. Global or static
C++ objects with constructors are probably not a good idea.

## [Writing C is hard; are there any alternatives?](#id5)[Â¶](#writing-c-is-hard-are-there-any-alternatives "Link to this heading")

There are a number of alternatives to writing your own C extensions, depending
on what youâre trying to do. [Recommended third party tools](../c-api/intro.html#c-api-tools)
offer both simpler and more sophisticated approaches to creating C and C++
extensions for Python.

## [How can I execute arbitrary Python statements from C?](#id6)[Â¶](#how-can-i-execute-arbitrary-python-statements-from-c "Link to this heading")

The highest-level function to do this is [`PyRun_SimpleString()`](../c-api/veryhigh.html#c.PyRun_SimpleString "PyRun_SimpleString") which takes
a single string argument to be executed in the context of the module
`__main__` and returns `0` for success and `-1` when an exception occurred
(including [`SyntaxError`](../library/exceptions.html#SyntaxError "SyntaxError")). If you want more control, use
[`PyRun_String()`](../c-api/veryhigh.html#c.PyRun_String "PyRun_String"); see the source for `PyRun_SimpleString()` in
`Python/pythonrun.c`.

## [How can I evaluate an arbitrary Python expression from C?](#id7)[Â¶](#how-can-i-evaluate-an-arbitrary-python-expression-from-c "Link to this heading")

Call the function [`PyRun_String()`](../c-api/veryhigh.html#c.PyRun_String "PyRun_String") from the previous question with the
start symbol [`Py_eval_input`](../c-api/veryhigh.html#c.Py_eval_input "Py_eval_input"); it parses an expression, evaluates it and
returns its value.

## [How do I extract C values from a Python object?](#id8)[Â¶](#how-do-i-extract-c-values-from-a-python-object "Link to this heading")

That depends on the objectâs type. If itâs a tuple, [`PyTuple_Size()`](../c-api/tuple.html#c.PyTuple_Size "PyTuple_Size")
returns its length and [`PyTuple_GetItem()`](../c-api/tuple.html#c.PyTuple_GetItem "PyTuple_GetItem") returns the item at a specified
index. Lists have similar functions, [`PyList_Size()`](../c-api/list.html#c.PyList_Size "PyList_Size") and
[`PyList_GetItem()`](../c-api/list.html#c.PyList_GetItem "PyList_GetItem").

For bytes, [`PyBytes_Size()`](../c-api/bytes.html#c.PyBytes_Size "PyBytes_Size") returns its length and
[`PyBytes_AsStringAndSize()`](../c-api/bytes.html#c.PyBytes_AsStringAndSize "PyBytes_AsStringAndSize") provides a pointer to its value and its
length. Note that Python bytes objects may contain null bytes so Câs
`strlen()` should not be used.

To test the type of an object, first make sure it isnât `NULL`, and then use
[`PyBytes_Check()`](../c-api/bytes.html#c.PyBytes_Check "PyBytes_Check"), [`PyTuple_Check()`](../c-api/tuple.html#c.PyTuple_Check "PyTuple_Check"), [`PyList_Check()`](../c-api/list.html#c.PyList_Check "PyList_Check"), etc.

There is also a high-level API to Python objects which is provided by the
so-called âabstractâ interface â read `Include/abstract.h` for further
details. It allows interfacing with any kind of Python sequence using calls
like [`PySequence_Length()`](../c-api/sequence.html#c.PySequence_Length "PySequence_Length"), [`PySequence_GetItem()`](../c-api/sequence.html#c.PySequence_GetItem "PySequence_GetItem"), etc. as well
as many other useful protocols such as numbers ([`PyNumber_Index()`](../c-api/number.html#c.PyNumber_Index "PyNumber_Index") et
al.) and mappings in the PyMapping APIs.

## [How do I use Py\_BuildValue() to create a tuple of arbitrary length?](#id9)[Â¶](#how-do-i-use-py-buildvalue-to-create-a-tuple-of-arbitrary-length "Link to this heading")

You canât. Use [`PyTuple_Pack()`](../c-api/tuple.html#c.PyTuple_Pack "PyTuple_Pack") instead.

## [How do I call an objectâs method from C?](#id10)[Â¶](#how-do-i-call-an-object-s-method-from-c "Link to this heading")

The [`PyObject_CallMethod()`](../c-api/call.html#c.PyObject_CallMethod "PyObject_CallMethod") function can be used to call an arbitrary
method of an object. The parameters are the object, the name of the method to
call, a format string like that used with [`Py_BuildValue()`](../c-api/arg.html#c.Py_BuildValue "Py_BuildValue"), and the
argument values:

```
PyObject *
PyObject_CallMethod(PyObject *object, const char *method_name,
                    const char *arg_format, ...);
```

This works for any object that has methods â whether built-in or user-defined.
You are responsible for eventually [`Py_DECREF()`](../c-api/refcounting.html#c.Py_DECREF "Py_DECREF")âing the return value.

To call, e.g., a file objectâs âseekâ method with arguments 10, 0 (assuming the
file object pointer is âfâ):

```
res = PyObject_CallMethod(f, "seek", "(ii)", 10, 0);
if (res == NULL) {
        ... an exception occurred ...
}
else {
        Py_DECREF(res);
}
```

Note that since [`PyObject_CallObject()`](../c-api/call.html#c.PyObject_CallObject "PyObject_CallObject") *always* wants a tuple for the
argument list, to call a function without arguments, pass â()â for the format,
and to call a function with one argument, surround the argument in parentheses,
e.g. â(i)â.

## [How do I catch the output from PyErr\_Print() (or anything that prints to stdout/stderr)?](#id11)[Â¶](#how-do-i-catch-the-output-from-pyerr-print-or-anything-that-prints-to-stdout-stderr "Link to this heading")

In Python code, define an object that supports the `write()` method. Assign
this object to [`sys.stdout`](../library/sys.html#sys.stdout "sys.stdout") and [`sys.stderr`](../library/sys.html#sys.stderr "sys.stderr"). Call print\_error, or
just allow the standard traceback mechanism to work. Then, the output will go
wherever your `write()` method sends it.

The easiest way to do this is to use the [`io.StringIO`](../library/io.html#io.StringIO "io.StringIO") class:

```
>>> import io, sys
>>> sys.stdout = io.StringIO()
>>> print('foo')
>>> print('hello world!')
>>> sys.stderr.write(sys.stdout.getvalue())
foo
hello world!
```

A custom object to do the same would look like this:

```
>>> import io, sys
>>> class StdoutCatcher(io.TextIOBase):
...     def __init__(self):
...         self.data = []
...     def write(self, stuff):
...         self.data.append(stuff)
...
>>> import sys
>>> sys.stdout = StdoutCatcher()
>>> print('foo')
>>> print('hello world!')
>>> sys.stderr.write(''.join(sys.stdout.data))
foo
hello world!
```

## [How do I access a module written in Python from C?](#id12)[Â¶](#how-do-i-access-a-module-written-in-python-from-c "Link to this heading")

You can get a pointer to the module object as follows:

```
module = PyImport_ImportModule("<modulename>");
```

If the module hasnât been imported yet (i.e. it is not yet present in
[`sys.modules`](../library/sys.html#sys.modules "sys.modules")), this initializes the module; otherwise it simply returns
the value of `sys.modules["<modulename>"]`. Note that it doesnât enter the
module into any namespace â it only ensures it has been initialized and is
stored in `sys.modules`.

You can then access the moduleâs attributes (i.e. any name defined in the
module) as follows:

```
attr = PyObject_GetAttrString(module, "<attrname>");
```

Calling [`PyObject_SetAttrString()`](../c-api/object.html#c.PyObject_SetAttrString "PyObject_SetAttrString") to assign to variables in the module
also works.

## [How do I interface to C++ objects from Python?](#id13)[Â¶](#how-do-i-interface-to-c-objects-from-python "Link to this heading")

Depending on your requirements, there are many approaches. To do this manually,
begin by reading [the âExtending and Embeddingâ document](../extending/index.html#extending-index). Realize that for the Python run-time system, there isnât a
whole lot of difference between C and C++ â so the strategy of building a new
Python type around a C structure (pointer) type will also work for C++ objects.

For C++ libraries, see [Writing C is hard; are there any alternatives?](#c-wrapper-software).

## [I added a module using the Setup file and the make fails; why?](#id14)[Â¶](#i-added-a-module-using-the-setup-file-and-the-make-fails-why "Link to this heading")

Setup must end in a newline, if there is no newline there, the build process
fails. (Fixing this requires some ugly shell script hackery, and this bug is so
minor that it doesnât seem worth the effort.)

## [How do I debug an extension?](#id15)[Â¶](#how-do-i-debug-an-extension "Link to this heading")

When using GDB with dynamically loaded extensions, you canât set a breakpoint in
your extension until your extension is loaded.

In your `.gdbinit` file (or interactively), add the command:

```
br _PyImport_LoadDynamicModule
```

Then, when you run GDB:

```
$ gdb /local/bin/python
gdb) run myscript.py
gdb) continue # repeat until your extension is loaded
gdb) finish   # so that your extension is loaded
gdb) br myfunction.c:50
gdb) continue
```

## [I want to compile a Python module on my Linux system, but some files are missing. Why?](#id16)[Â¶](#i-want-to-compile-a-python-module-on-my-linux-system-but-some-files-are-missing-why "Link to this heading")

Most packaged versions of Python omit some files
required for compiling Python extensions.

For Red Hat, install the python3-devel RPM to get the necessary files.

For Debian, run `apt-get install python3-dev`.

## [How do I tell âincomplete inputâ from âinvalid inputâ?](#id17)[Â¶](#how-do-i-tell-incomplete-input-from-invalid-input "Link to this heading")

Sometimes you want to emulate the Python interactive interpreterâs behavior,
where it gives you a continuation prompt when the input is incomplete (e.g. you
typed the start of an âifâ statement or you didnât close your parentheses or
triple string quotes), but it gives you a syntax error message immediately when
the input is invalid.

In Python you can use the [`codeop`](../library/codeop.html#module-codeop "codeop: Compile (possibly incomplete) Python code.") module, which approximates the parserâs
behavior sufficiently. IDLE uses this, for example.

The easiest way to do it in C is to call [`PyRun_InteractiveLoop()`](../c-api/veryhigh.html#c.PyRun_InteractiveLoop "PyRun_InteractiveLoop") (perhaps
in a separate thread) and let the Python interpreter handle the input for
you. You can also set the [`PyOS_ReadlineFunctionPointer()`](../c-api/veryhigh.html#c.PyOS_ReadlineFunctionPointer "PyOS_ReadlineFunctionPointer") to point at your
custom input function. See `Modules/readline.c` and `Parser/myreadline.c`
for more hints.

## [How do I find undefined g++ symbols \_\_builtin\_new or \_\_pure\_virtual?](#id18)[Â¶](#how-do-i-find-undefined-g-symbols-builtin-new-or-pure-virtual "Link to this heading")

To dynamically load g++ extension modules, you must recompile Python, relink it
using g++ (change LINKCC in the Python Modules Makefile), and link your
extension module using g++ (e.g., `g++ -shared -o mymodule.so mymodule.o`).

## [Can I create an object class with some methods implemented in C and others in Python (e.g. through inheritance)?](#id19)[Â¶](#can-i-create-an-object-class-with-some-methods-implemented-in-c-and-others-in-python-e-g-through-inheritance "Link to this heading")

Yes, you can inherit from built-in classes such as [`int`](../library/functions.html#int "int"), [`list`](../library/stdtypes.html#list "list"),
[`dict`](../library/stdtypes.html#dict "dict"), etc.

The Boost Python Library (BPL, <https://www.boost.org/libs/python/doc/index.html>)
provides a way of doing this from C++ (i.e. you can inherit from an extension
class written in C++ using the BPL).