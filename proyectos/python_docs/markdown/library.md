# [Library and Extension FAQ](#id1)[Â¶](#library-and-extension-faq "Link to this heading")

Contents

* [Library and Extension FAQ](#library-and-extension-faq)

  + [General Library Questions](#general-library-questions)

    - [How do I find a module or application to perform task X?](#how-do-i-find-a-module-or-application-to-perform-task-x)
    - [Where is the math.py (socket.py, regex.py, etc.) source file?](#where-is-the-math-py-socket-py-regex-py-etc-source-file)
    - [How do I make a Python script executable on Unix?](#how-do-i-make-a-python-script-executable-on-unix)
    - [Is there a curses/termcap package for Python?](#is-there-a-curses-termcap-package-for-python)
    - [Is there an equivalent to Câs onexit() in Python?](#is-there-an-equivalent-to-c-s-onexit-in-python)
    - [Why donât my signal handlers work?](#why-don-t-my-signal-handlers-work)
  + [Common tasks](#common-tasks)

    - [How do I test a Python program or component?](#how-do-i-test-a-python-program-or-component)
    - [How do I create documentation from doc strings?](#how-do-i-create-documentation-from-doc-strings)
    - [How do I get a single keypress at a time?](#how-do-i-get-a-single-keypress-at-a-time)
  + [Threads](#threads)

    - [How do I program using threads?](#how-do-i-program-using-threads)
    - [None of my threads seem to run: why?](#none-of-my-threads-seem-to-run-why)
    - [How do I parcel out work among a bunch of worker threads?](#how-do-i-parcel-out-work-among-a-bunch-of-worker-threads)
    - [What kinds of global value mutation are thread-safe?](#what-kinds-of-global-value-mutation-are-thread-safe)
    - [Canât we get rid of the Global Interpreter Lock?](#can-t-we-get-rid-of-the-global-interpreter-lock)
  + [Input and Output](#input-and-output)

    - [How do I delete a file? (And other file questionsâ¦)](#how-do-i-delete-a-file-and-other-file-questions)
    - [How do I copy a file?](#how-do-i-copy-a-file)
    - [How do I read (or write) binary data?](#how-do-i-read-or-write-binary-data)
    - [I canât seem to use os.read() on a pipe created with os.popen(); why?](#i-can-t-seem-to-use-os-read-on-a-pipe-created-with-os-popen-why)
    - [How do I access the serial (RS232) port?](#how-do-i-access-the-serial-rs232-port)
    - [Why doesnât closing sys.stdout (stdin, stderr) really close it?](#why-doesn-t-closing-sys-stdout-stdin-stderr-really-close-it)
  + [Network/Internet Programming](#network-internet-programming)

    - [What WWW tools are there for Python?](#what-www-tools-are-there-for-python)
    - [What module should I use to help with generating HTML?](#what-module-should-i-use-to-help-with-generating-html)
    - [How do I send mail from a Python script?](#how-do-i-send-mail-from-a-python-script)
    - [How do I avoid blocking in the connect() method of a socket?](#how-do-i-avoid-blocking-in-the-connect-method-of-a-socket)
  + [Databases](#databases)

    - [Are there any interfaces to database packages in Python?](#are-there-any-interfaces-to-database-packages-in-python)
    - [How do you implement persistent objects in Python?](#how-do-you-implement-persistent-objects-in-python)
  + [Mathematics and Numerics](#mathematics-and-numerics)

    - [How do I generate random numbers in Python?](#how-do-i-generate-random-numbers-in-python)

## [General Library Questions](#id2)[Â¶](#general-library-questions "Link to this heading")

### [How do I find a module or application to perform task X?](#id3)[Â¶](#how-do-i-find-a-module-or-application-to-perform-task-x "Link to this heading")

Check [the Library Reference](../library/index.html#library-index) to see if thereâs a relevant
standard library module. (Eventually youâll learn whatâs in the standard
library and will be able to skip this step.)

For third-party packages, search the [Python Package Index](https://pypi.org) or try [Google](https://www.google.com) or
another web search engine. Searching for âPythonâ plus a keyword or two for
your topic of interest will usually find something helpful.

### [Where is the math.py (socket.py, regex.py, etc.) source file?](#id4)[Â¶](#where-is-the-math-py-socket-py-regex-py-etc-source-file "Link to this heading")

If you canât find a source file for a module it may be a built-in or
dynamically loaded module implemented in C, C++ or other compiled language.
In this case you may not have the source file or it may be something like
`mathmodule.c`, somewhere in a C source directory (not on the Python Path).

There are (at least) three kinds of modules in Python:

1. modules written in Python (.py);
2. modules written in C and dynamically loaded (.dll, .pyd, .so, .sl, etc);
3. modules written in C and linked with the interpreter; to get a list of these,
   type:

   ```
   import sys
   print(sys.builtin_module_names)
   ```

### [How do I make a Python script executable on Unix?](#id5)[Â¶](#how-do-i-make-a-python-script-executable-on-unix "Link to this heading")

You need to do two things: the script fileâs mode must be executable and the
first line must begin with `#!` followed by the path of the Python
interpreter.

The first is done by executing `chmod +x scriptfile` or perhaps `chmod 755
scriptfile`.

The second can be done in a number of ways. The most straightforward way is to
write

```
#!/usr/local/bin/python
```

as the very first line of your file, using the pathname for where the Python
interpreter is installed on your platform.

If you would like the script to be independent of where the Python interpreter
lives, you can use the **env** program. Almost all Unix variants support
the following, assuming the Python interpreter is in a directory on the userâs
`PATH`:

```
#!/usr/bin/env python
```

*Donât* do this for CGI scripts. The `PATH` variable for CGI scripts is
often very minimal, so you need to use the actual absolute pathname of the
interpreter.

Occasionally, a userâs environment is so full that the **/usr/bin/env**
program fails; or thereâs no env program at all. In that case, you can try the
following hack (due to Alex Rezinsky):

```
#! /bin/sh
""":"
exec python $0 ${1+"$@"}
"""
```

The minor disadvantage is that this defines the scriptâs \_\_doc\_\_ string.
However, you can fix that by adding

```
__doc__ = """...Whatever..."""
```

### [Is there a curses/termcap package for Python?](#id6)[Â¶](#is-there-a-curses-termcap-package-for-python "Link to this heading")

For Unix variants: The standard Python source distribution comes with a curses
module in the [Modules](https://github.com/python/cpython/tree/3.14/Modules) subdirectory, though itâs not compiled by default.
(Note that this is not available in the Windows distribution â there is no
curses module for Windows.)

The [`curses`](../library/curses.html#module-curses "curses: An interface to the curses library, providing portable terminal handling.") module supports basic curses features as well as many additional
functions from ncurses and SYSV curses such as colour, alternative character set
support, pads, and mouse support. This means the module isnât compatible with
operating systems that only have BSD curses, but there donât seem to be any
currently maintained OSes that fall into this category.

### [Is there an equivalent to Câs onexit() in Python?](#id7)[Â¶](#is-there-an-equivalent-to-c-s-onexit-in-python "Link to this heading")

The [`atexit`](../library/atexit.html#module-atexit "atexit: Register and execute cleanup functions.") module provides a register function that is similar to Câs
`onexit()`.

### [Why donât my signal handlers work?](#id8)[Â¶](#why-don-t-my-signal-handlers-work "Link to this heading")

The most common problem is that the signal handler is declared with the wrong
argument list. It is called as

```
handler(signum, frame)
```

so it should be declared with two parameters:

```
def handler(signum, frame):
    ...
```

## [Common tasks](#id9)[Â¶](#common-tasks "Link to this heading")

### [How do I test a Python program or component?](#id10)[Â¶](#how-do-i-test-a-python-program-or-component "Link to this heading")

Python comes with two testing frameworks. The [`doctest`](../library/doctest.html#module-doctest "doctest: Test pieces of code within docstrings.") module finds
examples in the docstrings for a module and runs them, comparing the output with
the expected output given in the docstring.

The [`unittest`](../library/unittest.html#module-unittest "unittest: Unit testing framework for Python.") module is a fancier testing framework modelled on Java and
Smalltalk testing frameworks.

To make testing easier, you should use good modular design in your program.
Your program should have almost all functionality
encapsulated in either functions or class methods â and this sometimes has the
surprising and delightful effect of making the program run faster (because local
variable accesses are faster than global accesses). Furthermore the program
should avoid depending on mutating global variables, since this makes testing
much more difficult to do.

The âglobal main logicâ of your program may be as simple as

```
if __name__ == "__main__":
    main_logic()
```

at the bottom of the main module of your program.

Once your program is organized as a tractable collection of function and class
behaviours, you should write test functions that exercise the behaviours. A
test suite that automates a sequence of tests can be associated with each module.
This sounds like a lot of work, but since Python is so terse and flexible itâs
surprisingly easy. You can make coding much more pleasant and fun by writing
your test functions in parallel with the âproduction codeâ, since this makes it
easy to find bugs and even design flaws earlier.

âSupport modulesâ that are not intended to be the main module of a program may
include a self-test of the module.

```
if __name__ == "__main__":
    self_test()
```

Even programs that interact with complex external interfaces may be tested when
the external interfaces are unavailable by using âfakeâ interfaces implemented
in Python.

### [How do I create documentation from doc strings?](#id11)[Â¶](#how-do-i-create-documentation-from-doc-strings "Link to this heading")

The [`pydoc`](../library/pydoc.html#module-pydoc "pydoc: Documentation generator and online help system.") module can create HTML from the doc strings in your Python
source code. An alternative for creating API documentation purely from
docstrings is [epydoc](https://epydoc.sourceforge.net/). [Sphinx](https://www.sphinx-doc.org) can also include docstring content.

### [How do I get a single keypress at a time?](#id12)[Â¶](#how-do-i-get-a-single-keypress-at-a-time "Link to this heading")

For Unix variants there are several solutions. Itâs straightforward to do this
using curses, but curses is a fairly large module to learn.

## [Threads](#id13)[Â¶](#threads "Link to this heading")

### [How do I program using threads?](#id14)[Â¶](#how-do-i-program-using-threads "Link to this heading")

Be sure to use the [`threading`](../library/threading.html#module-threading "threading: Thread-based parallelism.") module and not the [`_thread`](../library/_thread.html#module-_thread "_thread: Low-level threading API.") module.
The `threading` module builds convenient abstractions on top of the
low-level primitives provided by the `_thread` module.

### [None of my threads seem to run: why?](#id15)[Â¶](#none-of-my-threads-seem-to-run-why "Link to this heading")

As soon as the main thread exits, all threads are killed. Your main thread is
running too quickly, giving the threads no time to do any work.

A simple fix is to add a sleep to the end of the program thatâs long enough for
all the threads to finish:

```
import threading, time

def thread_task(name, n):
    for i in range(n):
        print(name, i)

for i in range(10):
    T = threading.Thread(target=thread_task, args=(str(i), i))
    T.start()

time.sleep(10)  # <---------------------------!
```

But now (on many platforms) the threads donât run in parallel, but appear to run
sequentially, one at a time! The reason is that the OS thread scheduler doesnât
start a new thread until the previous thread is blocked.

A simple fix is to add a tiny sleep to the start of the run function:

```
def thread_task(name, n):
    time.sleep(0.001)  # <--------------------!
    for i in range(n):
        print(name, i)

for i in range(10):
    T = threading.Thread(target=thread_task, args=(str(i), i))
    T.start()

time.sleep(10)
```

Instead of trying to guess a good delay value for [`time.sleep()`](../library/time.html#time.sleep "time.sleep"),
itâs better to use some kind of semaphore mechanism. One idea is to use the
[`queue`](../library/queue.html#module-queue "queue: A synchronized queue class.") module to create a queue object, let each thread append a token to
the queue when it finishes, and let the main thread read as many tokens from the
queue as there are threads.

### [How do I parcel out work among a bunch of worker threads?](#id16)[Â¶](#how-do-i-parcel-out-work-among-a-bunch-of-worker-threads "Link to this heading")

The easiest way is to use the [`concurrent.futures`](../library/concurrent.futures.html#module-concurrent.futures "concurrent.futures: Execute computations concurrently using threads or processes.") module,
especially the [`ThreadPoolExecutor`](../library/concurrent.futures.html#concurrent.futures.ThreadPoolExecutor "concurrent.futures.ThreadPoolExecutor") class.

Or, if you want fine control over the dispatching algorithm, you can write
your own logic manually. Use the [`queue`](../library/queue.html#module-queue "queue: A synchronized queue class.") module to create a queue
containing a list of jobs. The [`Queue`](../library/queue.html#queue.Queue "queue.Queue") class maintains a
list of objects and has a `.put(obj)` method that adds items to the queue and
a `.get()` method to return them. The class will take care of the locking
necessary to ensure that each job is handed out exactly once.

Hereâs a trivial example:

```
import threading, queue, time

# The worker thread gets jobs off the queue.  When the queue is empty, it
# assumes there will be no more work and exits.
# (Realistically workers will run until terminated.)
def worker():
    print('Running worker')
    time.sleep(0.1)
    while True:
        try:
            arg = q.get(block=False)
        except queue.Empty:
            print('Worker', threading.current_thread(), end=' ')
            print('queue empty')
            break
        else:
            print('Worker', threading.current_thread(), end=' ')
            print('running with argument', arg)
            time.sleep(0.5)

# Create queue
q = queue.Queue()

# Start a pool of 5 workers
for i in range(5):
    t = threading.Thread(target=worker, name='worker %i' % (i+1))
    t.start()

# Begin adding work to the queue
for i in range(50):
    q.put(i)

# Give threads time to run
print('Main thread sleeping')
time.sleep(5)
```

When run, this will produce the following output:

```
Running worker
Running worker
Running worker
Running worker
Running worker
Main thread sleeping
Worker <Thread(worker 1, started 130283832797456)> running with argument 0
Worker <Thread(worker 2, started 130283824404752)> running with argument 1
Worker <Thread(worker 3, started 130283816012048)> running with argument 2
Worker <Thread(worker 4, started 130283807619344)> running with argument 3
Worker <Thread(worker 5, started 130283799226640)> running with argument 4
Worker <Thread(worker 1, started 130283832797456)> running with argument 5
...
```

Consult the moduleâs documentation for more details; the [`Queue`](../library/queue.html#queue.Queue "queue.Queue")
class provides a featureful interface.

### [What kinds of global value mutation are thread-safe?](#id17)[Â¶](#what-kinds-of-global-value-mutation-are-thread-safe "Link to this heading")

A [global interpreter lock](../glossary.html#term-global-interpreter-lock) (GIL) is used internally to ensure that only one
thread runs in the Python VM at a time. In general, Python offers to switch
among threads only between bytecode instructions; how frequently it switches can
be set via [`sys.setswitchinterval()`](../library/sys.html#sys.setswitchinterval "sys.setswitchinterval"). Each bytecode instruction and
therefore all the C implementation code reached from each instruction is
therefore atomic from the point of view of a Python program.

In theory, this means an exact accounting requires an exact understanding of the
PVM bytecode implementation. In practice, it means that operations on shared
variables of built-in data types (ints, lists, dicts, etc) that âlook atomicâ
really are.

For example, the following operations are all atomic (L, L1, L2 are lists, D,
D1, D2 are dicts, x, y are objects, i, j are ints):

```
L.append(x)
L1.extend(L2)
x = L[i]
x = L.pop()
L1[i:j] = L2
L.sort()
x = y
x.field = y
D[x] = y
D1.update(D2)
D.keys()
```

These arenât:

```
i = i+1
L.append(L[-1])
L[i] = L[j]
D[x] = D[x] + 1
```

Operations that replace other objects may invoke those other objectsâ
[`__del__()`](../reference/datamodel.html#object.__del__ "object.__del__") method when their reference count reaches zero, and that can
affect things. This is especially true for the mass updates to dictionaries and
lists. When in doubt, use a mutex!

### [Canât we get rid of the Global Interpreter Lock?](#id18)[Â¶](#can-t-we-get-rid-of-the-global-interpreter-lock "Link to this heading")

The [global interpreter lock](../glossary.html#term-global-interpreter-lock) (GIL) is often seen as a hindrance to Pythonâs
deployment on high-end multiprocessor server machines, because a multi-threaded
Python program effectively only uses one CPU, due to the insistence that
(almost) all Python code can only run while the GIL is held.

With the approval of [**PEP 703**](https://peps.python.org/pep-0703/) work is now underway to remove the GIL from the
CPython implementation of Python. Initially it will be implemented as an
optional compiler flag when building the interpreter, and so separate
builds will be available with and without the GIL. Long-term, the hope is
to settle on a single build, once the performance implications of removing the
GIL are fully understood. Python 3.13 is likely to be the first release
containing this work, although it may not be completely functional in this
release.

The current work to remove the GIL is based on a
[fork of Python 3.9 with the GIL removed](https://github.com/colesbury/nogil)
by Sam Gross.
Prior to that,
in the days of Python 1.5, Greg Stein actually implemented a comprehensive
patch set (the âfree threadingâ patches) that removed the GIL and replaced it
with fine-grained locking. Adam Olsen did a similar experiment
in his [python-safethread](https://code.google.com/archive/p/python-safethread)
project. Unfortunately, both of these earlier experiments exhibited a sharp
drop in single-thread
performance (at least 30% slower), due to the amount of fine-grained locking
necessary to compensate for the removal of the GIL. The Python 3.9 fork
is the first attempt at removing the GIL with an acceptable performance
impact.

The presence of the GIL in current Python releases
doesnât mean that you canât make good use of Python on multi-CPU machines!
You just have to be creative with dividing the work up between multiple
*processes* rather than multiple *threads*. The
[`ProcessPoolExecutor`](../library/concurrent.futures.html#concurrent.futures.ProcessPoolExecutor "concurrent.futures.ProcessPoolExecutor") class in the new
[`concurrent.futures`](../library/concurrent.futures.html#module-concurrent.futures "concurrent.futures: Execute computations concurrently using threads or processes.") module provides an easy way of doing so; the
[`multiprocessing`](../library/multiprocessing.html#module-multiprocessing "multiprocessing: Process-based parallelism.") module provides a lower-level API in case you want
more control over dispatching of tasks.

Judicious use of C extensions will also help; if you use a C extension to
perform a time-consuming task, the extension can release the GIL while the
thread of execution is in the C code and allow other threads to get some work
done. Some standard library modules such as [`zlib`](../library/zlib.html#module-zlib "zlib: Low-level interface to compression and decompression routines compatible with gzip.") and [`hashlib`](../library/hashlib.html#module-hashlib "hashlib: Secure hash and message digest algorithms.")
already do this.

An alternative approach to reducing the impact of the GIL is
to make the GIL a per-interpreter-state lock rather than truly global.
This was [first implemented in Python 3.12](../whatsnew/3.12.html#whatsnew312-pep684) and is
available in the C API. A Python interface to it is expected in Python 3.13.
The main limitation to it at the moment is likely to be 3rd party extension
modules, since these must be written with multiple interpreters in mind in
order to be usable, so many older extension modules will not be usable.

## [Input and Output](#id19)[Â¶](#input-and-output "Link to this heading")

### [How do I delete a file? (And other file questionsâ¦)](#id20)[Â¶](#how-do-i-delete-a-file-and-other-file-questions "Link to this heading")

Use `os.remove(filename)` or `os.unlink(filename)`; for documentation, see
the [`os`](../library/os.html#module-os "os: Miscellaneous operating system interfaces.") module. The two functions are identical; [`unlink()`](../library/os.html#os.unlink "os.unlink") is simply
the name of the Unix system call for this function.

To remove a directory, use [`os.rmdir()`](../library/os.html#os.rmdir "os.rmdir"); use [`os.mkdir()`](../library/os.html#os.mkdir "os.mkdir") to create one.
`os.makedirs(path)` will create any intermediate directories in `path` that
donât exist. `os.removedirs(path)` will remove intermediate directories as
long as theyâre empty; if you want to delete an entire directory tree and its
contents, use [`shutil.rmtree()`](../library/shutil.html#shutil.rmtree "shutil.rmtree").

To rename a file, use `os.rename(old_path, new_path)`.

To truncate a file, open it using `f = open(filename, "rb+")`, and use
`f.truncate(offset)`; offset defaults to the current seek position. Thereâs
also `os.ftruncate(fd, offset)` for files opened with [`os.open()`](../library/os.html#os.open "os.open"), where
*fd* is the file descriptor (a small integer).

The [`shutil`](../library/shutil.html#module-shutil "shutil: High-level file operations, including copying.") module also contains a number of functions to work on files
including [`copyfile()`](../library/shutil.html#shutil.copyfile "shutil.copyfile"), [`copytree()`](../library/shutil.html#shutil.copytree "shutil.copytree"), and
[`rmtree()`](../library/shutil.html#shutil.rmtree "shutil.rmtree").

### [How do I copy a file?](#id21)[Â¶](#how-do-i-copy-a-file "Link to this heading")

The [`shutil`](../library/shutil.html#module-shutil "shutil: High-level file operations, including copying.") module contains a [`copyfile()`](../library/shutil.html#shutil.copyfile "shutil.copyfile") function.
Note that on Windows NTFS volumes, it does not copy
[alternate data streams](https://en.wikipedia.org/wiki/NTFS#Alternate_data_stream_(ADS))
nor [resource forks](https://en.wikipedia.org/wiki/Resource_fork)
on macOS HFS+ volumes, though both are now rarely used.
It also doesnât copy file permissions and metadata, though using
[`shutil.copy2()`](../library/shutil.html#shutil.copy2 "shutil.copy2") instead will preserve most (though not all) of it.

### [How do I read (or write) binary data?](#id22)[Â¶](#how-do-i-read-or-write-binary-data "Link to this heading")

To read or write complex binary data formats, itâs best to use the [`struct`](../library/struct.html#module-struct "struct: Interpret bytes as packed binary data.")
module. It allows you to take a string containing binary data (usually numbers)
and convert it to Python objects; and vice versa.

For example, the following code reads two 2-byte integers and one 4-byte integer
in big-endian format from a file:

```
import struct

with open(filename, "rb") as f:
    s = f.read(8)
    x, y, z = struct.unpack(">hhl", s)
```

The â>â in the format string forces big-endian data; the letter âhâ reads one
âshort integerâ (2 bytes), and âlâ reads one âlong integerâ (4 bytes) from the
string.

For data that is more regular (e.g. a homogeneous list of ints or floats),
you can also use the [`array`](../library/array.html#module-array "array: Space efficient arrays of uniformly typed numeric values.") module.

Note

To read and write binary data, it is mandatory to open the file in
binary mode (here, passing `"rb"` to [`open()`](../library/functions.html#open "open")). If you use
`"r"` instead (the default), the file will be open in text mode
and `f.read()` will return [`str`](../library/stdtypes.html#str "str") objects rather than
[`bytes`](../library/stdtypes.html#bytes "bytes") objects.

### [I canât seem to use os.read() on a pipe created with os.popen(); why?](#id23)[Â¶](#i-can-t-seem-to-use-os-read-on-a-pipe-created-with-os-popen-why "Link to this heading")

[`os.read()`](../library/os.html#os.read "os.read") is a low-level function which takes a file descriptor, a small
integer representing the opened file. [`os.popen()`](../library/os.html#os.popen "os.popen") creates a high-level
file object, the same type returned by the built-in [`open()`](../library/functions.html#open "open") function.
Thus, to read *n* bytes from a pipe *p* created with `os.popen()`, you need to
use `p.read(n)`.

### [How do I access the serial (RS232) port?](#id24)[Â¶](#how-do-i-access-the-serial-rs232-port "Link to this heading")

For Win32, OSX, Linux, BSD, Jython, IronPython:

> [pyserial](https://pypi.org/project/pyserial/)

For Unix, see a Usenet post by Mitch Chapman:

> <https://groups.google.com/groups?selm=34A04430.CF9@ohioee.com>

### [Why doesnât closing sys.stdout (stdin, stderr) really close it?](#id25)[Â¶](#why-doesn-t-closing-sys-stdout-stdin-stderr-really-close-it "Link to this heading")

Python [file objects](../glossary.html#term-file-object) are a high-level layer of
abstraction on low-level C file descriptors.

For most file objects you create in Python via the built-in [`open()`](../library/functions.html#open "open")
function, `f.close()` marks the Python file object as being closed from
Pythonâs point of view, and also arranges to close the underlying C file
descriptor. This also happens automatically in `f`âs destructor, when
`f` becomes garbage.

But stdin, stdout and stderr are treated specially by Python, because of the
special status also given to them by C. Running `sys.stdout.close()` marks
the Python-level file object as being closed, but does *not* close the
associated C file descriptor.

To close the underlying C file descriptor for one of these three, you should
first be sure thatâs what you really want to do (e.g., you may confuse
extension modules trying to do I/O). If it is, use [`os.close()`](../library/os.html#os.close "os.close"):

```
os.close(stdin.fileno())
os.close(stdout.fileno())
os.close(stderr.fileno())
```

Or you can use the numeric constants 0, 1 and 2, respectively.

## [Network/Internet Programming](#id26)[Â¶](#network-internet-programming "Link to this heading")

### [What WWW tools are there for Python?](#id27)[Â¶](#what-www-tools-are-there-for-python "Link to this heading")

See the chapters titled [Internet Protocols and Support](../library/internet.html#internet) and [Internet Data Handling](../library/netdata.html#netdata) in the Library
Reference Manual. Python has many modules that will help you build server-side
and client-side web systems.

A summary of available frameworks is maintained by Paul Boddie at
<https://wiki.python.org/moin/WebProgramming>.

### [What module should I use to help with generating HTML?](#id28)[Â¶](#what-module-should-i-use-to-help-with-generating-html "Link to this heading")

You can find a collection of useful links on the [Web Programming wiki page](https://wiki.python.org/moin/WebProgramming).

### [How do I send mail from a Python script?](#id29)[Â¶](#how-do-i-send-mail-from-a-python-script "Link to this heading")

Use the standard library module [`smtplib`](../library/smtplib.html#module-smtplib "smtplib: SMTP protocol client (requires sockets).").

Hereâs a very simple interactive mail sender that uses it. This method will
work on any host that supports an SMTP listener.

```
import sys, smtplib

fromaddr = input("From: ")
toaddrs  = input("To: ").split(',')
print("Enter message, end with ^D:")
msg = ''
while True:
    line = sys.stdin.readline()
    if not line:
        break
    msg += line

# The actual mail send
server = smtplib.SMTP('localhost')
server.sendmail(fromaddr, toaddrs, msg)
server.quit()
```

A Unix-only alternative uses sendmail. The location of the sendmail program
varies between systems; sometimes it is `/usr/lib/sendmail`, sometimes
`/usr/sbin/sendmail`. The sendmail manual page will help you out. Hereâs
some sample code:

```
import os

SENDMAIL = "/usr/sbin/sendmail"  # sendmail location
p = os.popen("%s -t -i" % SENDMAIL, "w")
p.write("To: receiver@example.com\n")
p.write("Subject: test\n")
p.write("\n")  # blank line separating headers from body
p.write("Some text\n")
p.write("some more text\n")
sts = p.close()
if sts != 0:
    print("Sendmail exit status", sts)
```

### [How do I avoid blocking in the connect() method of a socket?](#id30)[Â¶](#how-do-i-avoid-blocking-in-the-connect-method-of-a-socket "Link to this heading")

The [`select`](../library/select.html#module-select "select: Wait for I/O completion on multiple streams.") module is commonly used to help with asynchronous I/O on
sockets.

To prevent the TCP connect from blocking, you can set the socket to non-blocking
mode. Then when you do the [`connect()`](../library/socket.html#socket.socket.connect "socket.socket.connect"),
you will either connect immediately
(unlikely) or get an exception that contains the error number as `.errno`.
`errno.EINPROGRESS` indicates that the connection is in progress, but hasnât
finished yet. Different OSes will return different values, so youâre going to
have to check whatâs returned on your system.

You can use the [`connect_ex()`](../library/socket.html#socket.socket.connect_ex "socket.socket.connect_ex") method
to avoid creating an exception.
It will just return the errno value.
To poll, you can call `connect_ex()` again later
â `0` or `errno.EISCONN` indicate that youâre connected â or you can pass this
socket to [`select.select()`](../library/select.html#select.select "select.select") to check if itâs writable.

Note

The [`asyncio`](../library/asyncio.html#module-asyncio "asyncio: Asynchronous I/O.") module provides a general purpose single-threaded and
concurrent asynchronous library, which can be used for writing non-blocking
network code.
The third-party [Twisted](https://twisted.org/) library is
a popular and feature-rich alternative.

## [Databases](#id31)[Â¶](#databases "Link to this heading")

### [Are there any interfaces to database packages in Python?](#id32)[Â¶](#are-there-any-interfaces-to-database-packages-in-python "Link to this heading")

Yes.

Interfaces to disk-based hashes such as [`DBM`](../library/dbm.html#module-dbm.ndbm "dbm.ndbm: The New Database Manager") and [`GDBM`](../library/dbm.html#module-dbm.gnu "dbm.gnu: GNU database manager") are also included with standard Python. There is also the
[`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.") module, which provides a lightweight disk-based relational
database.

Support for most relational databases is available. See the
[DatabaseProgramming wiki page](https://wiki.python.org/moin/DatabaseProgramming) for details.

### [How do you implement persistent objects in Python?](#id33)[Â¶](#how-do-you-implement-persistent-objects-in-python "Link to this heading")

The [`pickle`](../library/pickle.html#module-pickle "pickle: Convert Python objects to streams of bytes and back.") library module solves this in a very general way (though you
still canât store things like open files, sockets or windows), and the
[`shelve`](../library/shelve.html#module-shelve "shelve: Python object persistence.") library module uses pickle and (g)dbm to create persistent
mappings containing arbitrary Python objects.

## [Mathematics and Numerics](#id34)[Â¶](#mathematics-and-numerics "Link to this heading")

### [How do I generate random numbers in Python?](#id35)[Â¶](#how-do-i-generate-random-numbers-in-python "Link to this heading")

The standard module [`random`](../library/random.html#module-random "random: Generate pseudo-random numbers with various common distributions.") implements a random number generator. Usage
is simple:

```
import random
random.random()
```

This returns a random floating-point number in the range [0, 1).

There are also many other specialized generators in this module, such as:

* `randrange(a, b)` chooses an integer in the range [a, b).
* `uniform(a, b)` chooses a floating-point number in the range [a, b).
* `normalvariate(mean, sdev)` samples the normal (Gaussian) distribution.

Some higher-level functions operate on sequences directly, such as:

* `choice(S)` chooses a random element from a given sequence.
* `shuffle(L)` shuffles a list in-place, i.e. permutes it randomly.

Thereâs also a `Random` class you can instantiate to create independent
multiple random number generators.