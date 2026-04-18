# 3. Configure Python[Â¶](#configure-python "Link to this heading")

## 3.1. Build Requirements[Â¶](#build-requirements "Link to this heading")

To build CPython, you will need:

* A [C11](https://en.cppreference.com/w/c/11) compiler. [Optional C11
  features](https://en.wikipedia.org/wiki/C11_(C_standard_revision)#Optional_features)
  are not required.
* On Windows, Microsoft Visual Studio 2017 or later is required.
* Support for [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754)
  floating-point numbers and [floating-point Not-a-Number (NaN)](https://en.wikipedia.org/wiki/NaN#Floating_point).
* Support for threads.

Changed in version 3.5: On Windows, Visual Studio 2015 or later is now required.

Changed in version 3.6: Selected C99 features, like `<stdint.h>` and `static inline` functions,
are now required.

Changed in version 3.7: Thread support is now required.

Changed in version 3.11: C11 compiler, IEEE 754 and NaN support are now required.
On Windows, Visual Studio 2017 or later is required.

See also [**PEP 7**](https://peps.python.org/pep-0007/) âStyle Guide for C Codeâ and [**PEP 11**](https://peps.python.org/pep-0011/) âCPython platform
supportâ.

### 3.1.1. Requirements for optional modules[Â¶](#requirements-for-optional-modules "Link to this heading")

Some [optional modules](../glossary.html#term-optional-module) of the standard library
require third-party libraries installed for development
(for example, header files must be available).

Missing requirements are reported in the `configure` output.
Modules that are missing due to missing dependencies are listed near the end
of the `make` output,
sometimes using an internal name, for example, `_ctypes` for [`ctypes`](../library/ctypes.html#module-ctypes "ctypes: A foreign function library for Python.")
module.

If you distribute a CPython interpreter without optional modules,
itâs best practice to advise users, who generally expect that
standard library modules are available.

Dependencies to build optional modules are:

| Dependency | Minimum version | Python module |
| --- | --- | --- |
| [libbz2](https://sourceware.org/bzip2/) |  | [`bz2`](../library/bz2.html#module-bz2 "bz2: Interfaces for bzip2 compression and decompression.") |
| [libffi](https://sourceware.org/libffi/) | 3.3.0 recommended | [`ctypes`](../library/ctypes.html#module-ctypes "ctypes: A foreign function library for Python.") |
| [liblzma](https://tukaani.org/xz/) |  | [`lzma`](../library/lzma.html#module-lzma "lzma: A Python wrapper for the liblzma compression library.") |
| [libmpdec](https://www.bytereef.org/mpdecimal/doc/libmpdec/) | 2.5.0 | [`decimal`](../library/decimal.html#module-decimal "decimal: Implementation of the General Decimal Arithmetic Specification.") [[1]](#id7) |
| [libreadline](https://tiswww.case.edu/php/chet/readline/rltop.html) or [libedit](https://www.thrysoee.dk/editline/) [[2]](#id8) |  | [`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python.") |
| [libuuid](https://linux.die.net/man/3/libuuid) |  | `_uuid` [[3]](#id9) |
| [ncurses](https://gnu.org/software/ncurses/ncurses.html) [[4]](#id10) |  | [`curses`](../library/curses.html#module-curses "curses: An interface to the curses library, providing portable terminal handling.") |
| [OpenSSL](https://openssl-library.org/) | 3.0.18 recommended  (1.1.1 minimum) | [`ssl`](../library/ssl.html#module-ssl "ssl: TLS/SSL wrapper for socket objects"), [`hashlib`](../library/hashlib.html#module-hashlib "hashlib: Secure hash and message digest algorithms.") [[5]](#id11) |
| [SQLite](https://sqlite.org/) | 3.15.2 | [`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.") |
| [Tcl/Tk](https://www.tcl-lang.org/) | 8.5.12 | [`tkinter`](../library/tkinter.html#module-tkinter "tkinter: Interface to Tcl/Tk for graphical user interfaces"), [IDLE](../library/idle.html#idle), [`turtle`](../library/turtle.html#module-turtle "turtle: An educational framework for simple graphics applications") |
| [zlib](https://www.zlib.net) | 1.2.2.1 | [`zlib`](../library/zlib.html#module-zlib "zlib: Low-level interface to compression and decompression routines compatible with gzip."), [`gzip`](../library/gzip.html#module-gzip "gzip: Interfaces for gzip compression and decompression using file objects."), [`ensurepip`](../library/ensurepip.html#module-ensurepip "ensurepip: Bootstrapping the \"pip\" installer into an existing Python installation or virtual environment.") |
| [zstd](https://facebook.github.io/zstd/) | 1.4.5 | [`compression.zstd`](../library/compression.zstd.html#module-compression.zstd "compression.zstd: Low-level interface to compression and decompression routines in the zstd library.") |

[[1](#id2)]

If *libmpdec* is not available, the [`decimal`](../library/decimal.html#module-decimal "decimal: Implementation of the General Decimal Arithmetic Specification.") module will use
a pure-Python implementation.
See [`--with-system-libmpdec`](#cmdoption-with-system-libmpdec) for details.


[[2](#id3)]

See [`--with-readline`](#cmdoption-with-readline) for choosing the backend for the
[`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python.") module.


[[3](#id4)]

The [`uuid`](../library/uuid.html#module-uuid "uuid: UUID objects (universally unique identifiers) according to RFC 9562") module uses `_uuid` to generate âsafeâ UUIDs.
See the module documentation for details.


[[4](#id5)]

The [`curses`](../library/curses.html#module-curses "curses: An interface to the curses library, providing portable terminal handling.") module requires the `libncurses` or `libncursesw`
library.
The [`curses.panel`](../library/curses.panel.html#module-curses.panel "curses.panel: A panel stack extension that adds depth to  curses windows.") module additionally requires the `libpanel` or
`libpanelw` library.


[[5](#id6)]

If OpenSSL is not available, the [`hashlib`](../library/hashlib.html#module-hashlib "hashlib: Secure hash and message digest algorithms.") module will use
bundled implementations of several hash functions.
See [`--with-builtin-hashlib-hashes`](#cmdoption-with-builtin-hashlib-hashes) for *forcing* usage of OpenSSL.

Note that the table does not include all optional modules; in particular,
platform-specific modules like [`winreg`](../library/winreg.html#module-winreg "winreg: Routines and objects for manipulating the Windows registry.") are not listed here.

See also

* The [devguide](https://devguide.python.org/getting-started/setup-building/#install-dependencies)
  includes a full list of dependencies required to build all modules and
  instructions on how to install them on common platforms.
* [`--with-system-expat`](#cmdoption-with-system-expat) allows building with an external
  [libexpat](https://libexpat.github.io/) library.
* [Options for third-party dependencies](#configure-options-for-dependencies)

Changed in version 3.1: Tcl/Tk version 8.3.1 is now required for [`tkinter`](../library/tkinter.html#module-tkinter "tkinter: Interface to Tcl/Tk for graphical user interfaces").

Changed in version 3.5: Tcl/Tk version 8.4 is now required for [`tkinter`](../library/tkinter.html#module-tkinter "tkinter: Interface to Tcl/Tk for graphical user interfaces").

Changed in version 3.7: OpenSSL 1.0.2 is now required for [`hashlib`](../library/hashlib.html#module-hashlib "hashlib: Secure hash and message digest algorithms.") and [`ssl`](../library/ssl.html#module-ssl "ssl: TLS/SSL wrapper for socket objects").

Changed in version 3.10: OpenSSL 1.1.1 is now required for [`hashlib`](../library/hashlib.html#module-hashlib "hashlib: Secure hash and message digest algorithms.") and [`ssl`](../library/ssl.html#module-ssl "ssl: TLS/SSL wrapper for socket objects").
SQLite 3.7.15 is now required for [`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.").

Changed in version 3.11: Tcl/Tk version 8.5.12 is now required for [`tkinter`](../library/tkinter.html#module-tkinter "tkinter: Interface to Tcl/Tk for graphical user interfaces").

Changed in version 3.13: SQLite 3.15.2 is now required for [`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.").

## 3.2. Generated files[Â¶](#generated-files "Link to this heading")

To reduce build dependencies, Python source code contains multiple generated
files. Commands to regenerate all generated files:

```
make regen-all
make regen-stdlib-module-names
make regen-limited-abi
make regen-configure
```

The `Makefile.pre.in` file documents generated files, their inputs, and tools used
to regenerate them. Search for `regen-*` make targets.

### 3.2.1. configure script[Â¶](#configure-script "Link to this heading")

The `make regen-configure` command regenerates the `aclocal.m4` file and
the `configure` script using the `Tools/build/regen-configure.sh` shell
script which uses an Ubuntu container to get the same tools versions and have a
reproducible output.

The container is optional, the following command can be run locally:

```
autoreconf -ivf -Werror
```

The generated files can change depending on the exact versions of the
tools used.
The container that CPython uses has
[Autoconf](https://gnu.org/software/autoconf) 2.72,
`aclocal` from [Automake](https://www.gnu.org/software/automake) 1.16.5,
and [pkg-config](https://www.freedesktop.org/wiki/Software/pkg-config/) 1.8.1.

Changed in version 3.13: Autoconf 2.71 and aclocal 1.16.5 and are now used to regenerate
`configure`.

Changed in version 3.14: Autoconf 2.72 is now used to regenerate `configure`.

## 3.3. Configure Options[Â¶](#configure-options "Link to this heading")

List all `configure` script options using:

```
./configure --help
```

See also the `Misc/SpecialBuilds.txt` in the Python source distribution.

### 3.3.1. General Options[Â¶](#general-options "Link to this heading")

--enable-loadable-sqlite-extensions[Â¶](#cmdoption-enable-loadable-sqlite-extensions "Link to this definition")
:   Support loadable extensions in the `_sqlite` extension module (default
    is no) of the [`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.") module.

    See the [`sqlite3.Connection.enable_load_extension()`](../library/sqlite3.html#sqlite3.Connection.enable_load_extension "sqlite3.Connection.enable_load_extension") method of the
    [`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.") module.

    Added in version 3.6.

--disable-ipv6[Â¶](#cmdoption-disable-ipv6 "Link to this definition")
:   Disable IPv6 support (enabled by default if supported), see the
    [`socket`](../library/socket.html#module-socket "socket: Low-level networking interface.") module.

--enable-big-digits=[15|30][Â¶](#cmdoption-enable-big-digits "Link to this definition")
:   Define the size in bits of Python [`int`](../library/functions.html#int "int") digits: 15 or 30 bits.

    By default, the digit size is 30.

    Define the `PYLONG_BITS_IN_DIGIT` to `15` or `30`.

    See [`sys.int_info.bits_per_digit`](../library/sys.html#sys.int_info "sys.int_info").

--with-suffix=SUFFIX[Â¶](#cmdoption-with-suffix "Link to this definition")
:   Set the Python executable suffix to *SUFFIX*.

    The default suffix is `.exe` on Windows and macOS (`python.exe`
    executable), `.js` on Emscripten node, `.html` on Emscripten browser,
    `.wasm` on WASI, and an empty string on other platforms (`python`
    executable).

    Changed in version 3.11: The default suffix on WASM platform is one of `.js`, `.html`
    or `.wasm`.

--with-tzpath=<list of absolute paths separated by pathsep>[Â¶](#cmdoption-with-tzpath "Link to this definition")
:   Select the default time zone search path for [`zoneinfo.TZPATH`](../library/zoneinfo.html#zoneinfo.TZPATH "zoneinfo.TZPATH").
    See the [Compile-time configuration](../library/zoneinfo.html#zoneinfo-data-compile-time-config) of the [`zoneinfo`](../library/zoneinfo.html#module-zoneinfo "zoneinfo: IANA time zone support") module.

    Default: `/usr/share/zoneinfo:/usr/lib/zoneinfo:/usr/share/lib/zoneinfo:/etc/zoneinfo`.

    See [`os.pathsep`](../library/os.html#os.pathsep "os.pathsep") path separator.

    Added in version 3.9.

--without-decimal-contextvar[Â¶](#cmdoption-without-decimal-contextvar "Link to this definition")
:   Build the `_decimal` extension module using a thread-local context rather
    than a coroutine-local context (default), see the [`decimal`](../library/decimal.html#module-decimal "decimal: Implementation of the General Decimal Arithmetic Specification.") module.

    See [`decimal.HAVE_CONTEXTVAR`](../library/decimal.html#decimal.HAVE_CONTEXTVAR "decimal.HAVE_CONTEXTVAR") and the [`contextvars`](../library/contextvars.html#module-contextvars "contextvars: Context Variables") module.

    Added in version 3.9.

--with-dbmliborder=<list of backend names>[Â¶](#cmdoption-with-dbmliborder "Link to this definition")
:   Override order to check db backends for the [`dbm`](../library/dbm.html#module-dbm "dbm: Interfaces to various Unix \"database\" formats.") module

    A valid value is a colon (`:`) separated string with the backend names:

    * `ndbm`;
    * `gdbm`;
    * `bdb`.

--without-c-locale-coercion[Â¶](#cmdoption-without-c-locale-coercion "Link to this definition")
:   Disable C locale coercion to a UTF-8 based locale (enabled by default).

    Donât define the `PY_COERCE_C_LOCALE` macro.

    See [`PYTHONCOERCECLOCALE`](cmdline.html#envvar-PYTHONCOERCECLOCALE) and the [**PEP 538**](https://peps.python.org/pep-0538/).

--with-platlibdir=DIRNAME[Â¶](#cmdoption-with-platlibdir "Link to this definition")
:   Python library directory name (default is `lib`).

    Fedora and SuSE use `lib64` on 64-bit platforms.

    See [`sys.platlibdir`](../library/sys.html#sys.platlibdir "sys.platlibdir").

    Added in version 3.9.

--with-wheel-pkg-dir=PATH[Â¶](#cmdoption-with-wheel-pkg-dir "Link to this definition")
:   Directory of wheel packages used by the [`ensurepip`](../library/ensurepip.html#module-ensurepip "ensurepip: Bootstrapping the \"pip\" installer into an existing Python installation or virtual environment.") module
    (none by default).

    Some Linux distribution packaging policies recommend against bundling
    dependencies. For example, Fedora installs wheel packages in the
    `/usr/share/python-wheels/` directory and donât install the
    `ensurepip._bundled` package.

    Added in version 3.10.

--with-pkg-config=[check|yes|no][Â¶](#cmdoption-with-pkg-config "Link to this definition")
:   Whether configure should use **pkg-config** to detect build
    dependencies.

    * `check` (default): **pkg-config** is optional
    * `yes`: **pkg-config** is mandatory
    * `no`: configure does not use **pkg-config** even when present

    Added in version 3.11.

--enable-pystats[Â¶](#cmdoption-enable-pystats "Link to this definition")
:   Turn on internal Python performance statistics gathering.

    By default, statistics gathering is off. Use `python3 -X pystats` command
    or set `PYTHONSTATS=1` environment variable to turn on statistics
    gathering at Python startup.

    At Python exit, dump statistics if statistics gathering was on and not
    cleared.

    Effects:

    * Add [`-X pystats`](cmdline.html#cmdoption-X) command line option.
    * Add `PYTHONSTATS` environment variable.
    * Define the `Py_STATS` macro.
    * Add functions to the [`sys`](../library/sys.html#module-sys "sys: Access system-specific parameters and functions.") module:

      + `sys._stats_on()`: Turns on statistics gathering.
      + `sys._stats_off()`: Turns off statistics gathering.
      + `sys._stats_clear()`: Clears the statistics.
      + `sys._stats_dump()`: Dump statistics to file, and clears the statistics.

    The statistics will be dumped to a arbitrary (probably unique) file in
    `/tmp/py_stats/` (Unix) or `C:\temp\py_stats\` (Windows). If that
    directory does not exist, results will be printed on stderr.

    Use `Tools/scripts/summarize_stats.py` to read the stats.

    Statistics:

    * Opcode:

      + Specialization: success, failure, hit, deferred, miss, deopt, failures;
      + Execution count;
      + Pair count.
    * Call:

      + Inlined Python calls;
      + PyEval calls;
      + Frames pushed;
      + Frame object created;
      + Eval calls: vector, generator, legacy, function VECTORCALL, build class,
        slot, function âexâ, API, method.
    * Object:

      + incref and decref;
      + interpreter incref and decref;
      + allocations: all, 512 bytes, 4 kiB, big;
      + free;
      + to/from free lists;
      + dictionary materialized/dematerialized;
      + type cache;
      + optimization attempts;
      + optimization traces created/executed;
      + uops executed.
    * Garbage collector:

      + Garbage collections;
      + Objects visited;
      + Objects collected.

    Added in version 3.11.

--disable-gil[Â¶](#cmdoption-disable-gil "Link to this definition")
:   Enables support for running Python without the [global interpreter
    lock](../glossary.html#term-global-interpreter-lock) (GIL): [free-threaded build](../glossary.html#term-free-threaded-build).

    Defines the `Py_GIL_DISABLED` macro and adds `"t"` to
    [`sys.abiflags`](../library/sys.html#sys.abiflags "sys.abiflags").

    See [Free-threaded CPython](../whatsnew/3.13.html#whatsnew313-free-threaded-cpython) for more detail.

    Added in version 3.13.

--enable-experimental-jit=[no|yes|yes-off|interpreter][Â¶](#cmdoption-enable-experimental-jit "Link to this definition")
:   Indicate how to integrate the [experimental just-in-time compiler](../whatsnew/3.14.html#whatsnew314-jit-compiler).

    * `no`: Donât build the JIT.
    * `yes`: Enable the JIT. To disable it at runtime, set the environment
      variable [`PYTHON_JIT=0`](cmdline.html#envvar-PYTHON_JIT).
    * `yes-off`: Build the JIT, but disable it by default. To enable it at
      runtime, set the environment variable [`PYTHON_JIT=1`](cmdline.html#envvar-PYTHON_JIT).
    * `interpreter`: Enable the âJIT interpreterâ (only useful for those
      debugging the JIT itself). To disable it at runtime, set the environment
      variable [`PYTHON_JIT=0`](cmdline.html#envvar-PYTHON_JIT).

    `--enable-experimental-jit=no` is the default behavior if the option is not
    provided, and `--enable-experimental-jit` is shorthand for
    `--enable-experimental-jit=yes`. See `Tools/jit/README.md` for more
    information, including how to install the necessary build-time dependencies.

    Note

    When building CPython with JIT enabled, ensure that your system has Python 3.11 or later installed.

    Added in version 3.13.

PKG\_CONFIG[Â¶](#cmdoption-arg-PKG_CONFIG "Link to this definition")
:   Path to `pkg-config` utility.

PKG\_CONFIG\_LIBDIR[Â¶](#cmdoption-arg-PKG_CONFIG_LIBDIR "Link to this definition")

PKG\_CONFIG\_PATH[Â¶](#cmdoption-arg-PKG_CONFIG_PATH "Link to this definition")
:   `pkg-config` options.

### 3.3.2. C compiler options[Â¶](#c-compiler-options "Link to this heading")

CC[Â¶](#cmdoption-arg-CC "Link to this definition")
:   C compiler command.

CFLAGS[Â¶](#cmdoption-arg-CFLAGS "Link to this definition")
:   C compiler flags.

CPP[Â¶](#cmdoption-arg-CPP "Link to this definition")
:   C preprocessor command.

CPPFLAGS[Â¶](#cmdoption-arg-CPPFLAGS "Link to this definition")
:   C preprocessor flags, e.g. `-Iinclude_dir`.

### 3.3.3. Linker options[Â¶](#linker-options "Link to this heading")

LDFLAGS[Â¶](#cmdoption-arg-LDFLAGS "Link to this definition")
:   Linker flags, e.g. `-Llibrary_directory`.

LIBS[Â¶](#cmdoption-arg-LIBS "Link to this definition")
:   Libraries to pass to the linker, e.g. `-llibrary`.

MACHDEP[Â¶](#cmdoption-arg-MACHDEP "Link to this definition")
:   Name for machine-dependent library files.

### 3.3.4. Options for third-party dependencies[Â¶](#options-for-third-party-dependencies "Link to this heading")

Added in version 3.11.

BZIP2\_CFLAGS[Â¶](#cmdoption-arg-BZIP2_CFLAGS "Link to this definition")

BZIP2\_LIBS[Â¶](#cmdoption-arg-BZIP2_LIBS "Link to this definition")
:   C compiler and linker flags to link Python to `libbz2`, used by [`bz2`](../library/bz2.html#module-bz2 "bz2: Interfaces for bzip2 compression and decompression.")
    module, overriding `pkg-config`.

CURSES\_CFLAGS[Â¶](#cmdoption-arg-CURSES_CFLAGS "Link to this definition")

CURSES\_LIBS[Â¶](#cmdoption-arg-CURSES_LIBS "Link to this definition")
:   C compiler and linker flags for `libncurses` or `libncursesw`, used by
    [`curses`](../library/curses.html#module-curses "curses: An interface to the curses library, providing portable terminal handling.") module, overriding `pkg-config`.

GDBM\_CFLAGS[Â¶](#cmdoption-arg-GDBM_CFLAGS "Link to this definition")

GDBM\_LIBS[Â¶](#cmdoption-arg-GDBM_LIBS "Link to this definition")
:   C compiler and linker flags for `gdbm`.

LIBEDIT\_CFLAGS[Â¶](#cmdoption-arg-LIBEDIT_CFLAGS "Link to this definition")

LIBEDIT\_LIBS[Â¶](#cmdoption-arg-LIBEDIT_LIBS "Link to this definition")
:   C compiler and linker flags for `libedit`, used by [`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python.") module,
    overriding `pkg-config`.

LIBFFI\_CFLAGS[Â¶](#cmdoption-arg-LIBFFI_CFLAGS "Link to this definition")

LIBFFI\_LIBS[Â¶](#cmdoption-arg-LIBFFI_LIBS "Link to this definition")
:   C compiler and linker flags for `libffi`, used by [`ctypes`](../library/ctypes.html#module-ctypes "ctypes: A foreign function library for Python.") module,
    overriding `pkg-config`.

LIBMPDEC\_CFLAGS[Â¶](#cmdoption-arg-LIBMPDEC_CFLAGS "Link to this definition")

LIBMPDEC\_LIBS[Â¶](#cmdoption-arg-LIBMPDEC_LIBS "Link to this definition")
:   C compiler and linker flags for `libmpdec`, used by [`decimal`](../library/decimal.html#module-decimal "decimal: Implementation of the General Decimal Arithmetic Specification.") module,
    overriding `pkg-config`.

    Note

    These environment variables have no effect unless
    [`--with-system-libmpdec`](#cmdoption-with-system-libmpdec) is specified.

LIBLZMA\_CFLAGS[Â¶](#cmdoption-arg-LIBLZMA_CFLAGS "Link to this definition")

LIBLZMA\_LIBS[Â¶](#cmdoption-arg-LIBLZMA_LIBS "Link to this definition")
:   C compiler and linker flags for `liblzma`, used by [`lzma`](../library/lzma.html#module-lzma "lzma: A Python wrapper for the liblzma compression library.") module,
    overriding `pkg-config`.

LIBREADLINE\_CFLAGS[Â¶](#cmdoption-arg-LIBREADLINE_CFLAGS "Link to this definition")

LIBREADLINE\_LIBS[Â¶](#cmdoption-arg-LIBREADLINE_LIBS "Link to this definition")
:   C compiler and linker flags for `libreadline`, used by [`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python.")
    module, overriding `pkg-config`.

LIBSQLITE3\_CFLAGS[Â¶](#cmdoption-arg-LIBSQLITE3_CFLAGS "Link to this definition")

LIBSQLITE3\_LIBS[Â¶](#cmdoption-arg-LIBSQLITE3_LIBS "Link to this definition")
:   C compiler and linker flags for `libsqlite3`, used by [`sqlite3`](../library/sqlite3.html#module-sqlite3 "sqlite3: A DB-API 2.0 implementation using SQLite 3.x.")
    module, overriding `pkg-config`.

LIBUUID\_CFLAGS[Â¶](#cmdoption-arg-LIBUUID_CFLAGS "Link to this definition")

LIBUUID\_LIBS[Â¶](#cmdoption-arg-LIBUUID_LIBS "Link to this definition")
:   C compiler and linker flags for `libuuid`, used by [`uuid`](../library/uuid.html#module-uuid "uuid: UUID objects (universally unique identifiers) according to RFC 9562") module,
    overriding `pkg-config`.

LIBZSTD\_CFLAGS[Â¶](#cmdoption-arg-LIBZSTD_CFLAGS "Link to this definition")

LIBZSTD\_LIBS[Â¶](#cmdoption-arg-LIBZSTD_LIBS "Link to this definition")
:   C compiler and linker flags for `libzstd`, used by [`compression.zstd`](../library/compression.zstd.html#module-compression.zstd "compression.zstd: Low-level interface to compression and decompression routines in the zstd library.") module,
    overriding `pkg-config`.

    Added in version 3.14.

PANEL\_CFLAGS[Â¶](#cmdoption-arg-PANEL_CFLAGS "Link to this definition")

PANEL\_LIBS[Â¶](#cmdoption-arg-PANEL_LIBS "Link to this definition")
:   C compiler and linker flags for PANEL, overriding `pkg-config`.

    C compiler and linker flags for `libpanel` or `libpanelw`, used by
    [`curses.panel`](../library/curses.panel.html#module-curses.panel "curses.panel: A panel stack extension that adds depth to  curses windows.") module, overriding `pkg-config`.

TCLTK\_CFLAGS[Â¶](#cmdoption-arg-TCLTK_CFLAGS "Link to this definition")

TCLTK\_LIBS[Â¶](#cmdoption-arg-TCLTK_LIBS "Link to this definition")
:   C compiler and linker flags for TCLTK, overriding `pkg-config`.

ZLIB\_CFLAGS[Â¶](#cmdoption-arg-ZLIB_CFLAGS "Link to this definition")

ZLIB\_LIBS[Â¶](#cmdoption-arg-ZLIB_LIBS "Link to this definition")
:   C compiler and linker flags for `libzlib`, used by [`gzip`](../library/gzip.html#module-gzip "gzip: Interfaces for gzip compression and decompression using file objects.") module,
    overriding `pkg-config`.

### 3.3.5. WebAssembly Options[Â¶](#webassembly-options "Link to this heading")

--enable-wasm-dynamic-linking[Â¶](#cmdoption-enable-wasm-dynamic-linking "Link to this definition")
:   Turn on dynamic linking support for WASM.

    Dynamic linking enables `dlopen`. File size of the executable
    increases due to limited dead code elimination and additional features.

    Added in version 3.11.

--enable-wasm-pthreads[Â¶](#cmdoption-enable-wasm-pthreads "Link to this definition")
:   Turn on pthreads support for WASM.

    Added in version 3.11.

### 3.3.6. Install Options[Â¶](#install-options "Link to this heading")

--prefix=PREFIX[Â¶](#cmdoption-prefix "Link to this definition")
:   Install architecture-independent files in PREFIX. On Unix, it
    defaults to `/usr/local`.

    This value can be retrieved at runtime using [`sys.prefix`](../library/sys.html#sys.prefix "sys.prefix").

    As an example, one can use `--prefix="$HOME/.local/"` to install
    a Python in its home directory.

--exec-prefix=EPREFIX[Â¶](#cmdoption-exec-prefix "Link to this definition")
:   Install architecture-dependent files in EPREFIX, defaults to [`--prefix`](#cmdoption-prefix).

    This value can be retrieved at runtime using [`sys.exec_prefix`](../library/sys.html#sys.exec_prefix "sys.exec_prefix").

--disable-test-modules[Â¶](#cmdoption-disable-test-modules "Link to this definition")
:   Donât build nor install test modules, like the [`test`](../library/test.html#module-test "test: Regression tests package containing the testing suite for Python.") package or the
    `_testcapi` extension module (built and installed by default).

    Added in version 3.10.

--with-ensurepip=[upgrade|install|no][Â¶](#cmdoption-with-ensurepip "Link to this definition")
:   Select the [`ensurepip`](../library/ensurepip.html#module-ensurepip "ensurepip: Bootstrapping the \"pip\" installer into an existing Python installation or virtual environment.") command run on Python installation:

    * `upgrade` (default): run `python -m ensurepip --altinstall --upgrade`
      command.
    * `install`: run `python -m ensurepip --altinstall` command;
    * `no`: donât run ensurepip;

    Added in version 3.6.

### 3.3.7. Performance options[Â¶](#performance-options "Link to this heading")

Configuring Python using `--enable-optimizations --with-lto` (PGO + LTO) is
recommended for best performance. The experimental `--enable-bolt` flag can
also be used to improve performance.

--enable-optimizations[Â¶](#cmdoption-enable-optimizations "Link to this definition")
:   Enable Profile Guided Optimization (PGO) using [`PROFILE_TASK`](#envvar-PROFILE_TASK)
    (disabled by default).

    The C compiler Clang requires `llvm-profdata` program for PGO. On
    macOS, GCC also requires it: GCC is just an alias to Clang on macOS.

    Disable also semantic interposition in libpython if `--enable-shared` and
    GCC is used: add `-fno-semantic-interposition` to the compiler and linker
    flags.

    Note

    During the build, you may encounter compiler warnings about
    profile data not being available for some source files.
    These warnings are harmless, as only a subset of the code is exercised
    during profile data acquisition.
    To disable these warnings on Clang, manually suppress them by adding
    `-Wno-profile-instr-unprofiled` to [`CFLAGS`](#envvar-CFLAGS).

    Added in version 3.6.

    Changed in version 3.10: Use `-fno-semantic-interposition` on GCC.

PROFILE\_TASK[Â¶](#envvar-PROFILE_TASK "Link to this definition")
:   Environment variable used in the Makefile: Python command line arguments for
    the PGO generation task.

    Default: `-m test --pgo --timeout=$(TESTTIMEOUT)`.

    Added in version 3.8.

    Changed in version 3.13: Task failure is no longer ignored silently.

--with-lto=[full|thin|no|yes][Â¶](#cmdoption-with-lto "Link to this definition")
:   Enable Link Time Optimization (LTO) in any build (disabled by default).

    The C compiler Clang requires `llvm-ar` for LTO (`ar` on macOS), as well
    as an LTO-aware linker (`ld.gold` or `lld`).

    Added in version 3.6.

    Added in version 3.11: To use ThinLTO feature, use `--with-lto=thin` on Clang.

    Changed in version 3.12: Use ThinLTO as the default optimization policy on Clang if the compiler accepts the flag.

--enable-bolt[Â¶](#cmdoption-enable-bolt "Link to this definition")
:   Enable usage of the [BOLT post-link binary optimizer](https://github.com/llvm/llvm-project/tree/main/bolt) (disabled by
    default).

    BOLT is part of the LLVM project but is not always included in their binary
    distributions. This flag requires that `llvm-bolt` and `merge-fdata`
    are available.

    BOLT is still a fairly new project so this flag should be considered
    experimental for now. Because this tool operates on machine code its success
    is dependent on a combination of the build environment + the other
    optimization configure args + the CPU architecture, and not all combinations
    are supported.
    BOLT versions before LLVM 16 are known to crash BOLT under some scenarios.
    Use of LLVM 16 or newer for BOLT optimization is strongly encouraged.

    The `BOLT_INSTRUMENT_FLAGS` and `BOLT_APPLY_FLAGS`
    **configure** variables can be defined to override the default set of
    arguments for **llvm-bolt** to instrument and apply BOLT data to
    binaries, respectively.

    Added in version 3.12.

BOLT\_APPLY\_FLAGS[Â¶](#cmdoption-arg-BOLT_APPLY_FLAGS "Link to this definition")
:   Arguments to `llvm-bolt` when creating a [BOLT optimized binary](https://github.com/facebookarchive/BOLT).

    Added in version 3.12.

BOLT\_INSTRUMENT\_FLAGS[Â¶](#cmdoption-arg-BOLT_INSTRUMENT_FLAGS "Link to this definition")
:   Arguments to `llvm-bolt` when instrumenting binaries.

    Added in version 3.12.

--with-computed-gotos[Â¶](#cmdoption-with-computed-gotos "Link to this definition")
:   Enable computed gotos in evaluation loop (enabled by default on supported
    compilers).

--with-tail-call-interp[Â¶](#cmdoption-with-tail-call-interp "Link to this definition")
:   Enable interpreters using tail calls in CPython. If enabled, enabling PGO
    ([`--enable-optimizations`](#cmdoption-enable-optimizations)) is highly recommended. This option specifically
    requires a C compiler with proper tail call support, and the
    [preserve\_none](https://clang.llvm.org/docs/AttributeReference.html#preserve-none)
    calling convention. For example, Clang 19 and newer supports this feature.

    Added in version 3.14.

--without-mimalloc[Â¶](#cmdoption-without-mimalloc "Link to this definition")
:   Disable the fast [mimalloc](../c-api/memory.html#mimalloc) allocator
    (enabled by default).

    This option cannot be used together with [`--disable-gil`](#cmdoption-disable-gil)
    because the [free-threaded](../glossary.html#term-free-threading) build requires mimalloc.

    See also [`PYTHONMALLOC`](cmdline.html#envvar-PYTHONMALLOC) environment variable.

--without-pymalloc[Â¶](#cmdoption-without-pymalloc "Link to this definition")
:   Disable the specialized Python memory allocator [pymalloc](../c-api/memory.html#pymalloc)
    (enabled by default).

    See also [`PYTHONMALLOC`](cmdline.html#envvar-PYTHONMALLOC) environment variable.

--without-doc-strings[Â¶](#cmdoption-without-doc-strings "Link to this definition")
:   Disable static documentation strings to reduce the memory footprint (enabled
    by default). Documentation strings defined in Python are not affected.

    Donât define the `WITH_DOC_STRINGS` macro.

    See the `PyDoc_STRVAR()` macro.

--enable-profiling[Â¶](#cmdoption-enable-profiling "Link to this definition")
:   Enable C-level code profiling with `gprof` (disabled by default).

--with-strict-overflow[Â¶](#cmdoption-with-strict-overflow "Link to this definition")
:   Add `-fstrict-overflow` to the C compiler flags (by default we add
    `-fno-strict-overflow` instead).

--without-remote-debug[Â¶](#cmdoption-without-remote-debug "Link to this definition")
:   Deactivate remote debugging support described in [**PEP 768**](https://peps.python.org/pep-0768/) (enabled by default).
    When this flag is provided the code that allows the interpreter to schedule the
    execution of a Python file in a separate process as described in [**PEP 768**](https://peps.python.org/pep-0768/) is
    not compiled. This includes both the functionality to schedule code to be executed
    and the functionality to receive code to be executed.

    Py\_REMOTE\_DEBUG[Â¶](#c.Py_REMOTE_DEBUG "Link to this definition")
    :   This macro is defined by default, unless Python is configured with
        [`--without-remote-debug`](#cmdoption-without-remote-debug).

        Note that even if the macro is defined, remote debugging may not be
        available (for example, on an incompatible platform).

    Added in version 3.14.

### 3.3.8. Python Debug Build[Â¶](#python-debug-build "Link to this heading")

A debug build is Python built with the [`--with-pydebug`](#cmdoption-with-pydebug) configure
option.

Effects of a debug build:

* Display all warnings by default: the list of default warning filters is empty
  in the [`warnings`](../library/warnings.html#module-warnings "warnings: Issue warning messages and control their disposition.") module.
* Add `d` to [`sys.abiflags`](../library/sys.html#sys.abiflags "sys.abiflags").
* Add `sys.gettotalrefcount()` function.
* Add [`-X showrefcount`](cmdline.html#cmdoption-X) command line option.
* Add [`-d`](cmdline.html#cmdoption-d) command line option and [`PYTHONDEBUG`](cmdline.html#envvar-PYTHONDEBUG) environment
  variable to debug the parser.
* Add support for the `__lltrace__` variable: enable low-level tracing in the
  bytecode evaluation loop if the variable is defined.
* Install [debug hooks on memory allocators](../c-api/memory.html#default-memory-allocators)
  to detect buffer overflow and other memory errors.
* Define `Py_DEBUG` and `Py_REF_DEBUG` macros.
* Add runtime checks: code surrounded by `#ifdef Py_DEBUG` and `#endif`.
  Enable `assert(...)` and `_PyObject_ASSERT(...)` assertions: donât set
  the `NDEBUG` macro (see also the [`--with-assertions`](#cmdoption-with-assertions) configure
  option). Main runtime checks:

  + Add sanity checks on the function arguments.
  + Unicode and int objects are created with their memory filled with a pattern
    to detect usage of uninitialized objects.
  + Ensure that functions which can clear or replace the current exception are
    not called with an exception raised.
  + Check that deallocator functions donât change the current exception.
  + The garbage collector ([`gc.collect()`](../library/gc.html#gc.collect "gc.collect") function) runs some basic checks
    on objects consistency.
  + The `Py_SAFE_DOWNCAST()` macro checks for integer underflow and
    overflow when downcasting from wide types to narrow types.

See also the [Python Development Mode](../library/devmode.html#devmode) and the
[`--with-trace-refs`](#cmdoption-with-trace-refs) configure option.

Changed in version 3.8: Release builds are now ABI compatible with debug builds: defining the
`Py_DEBUG` macro no longer implies the `Py_TRACE_REFS` macro (see the
[`--with-trace-refs`](#cmdoption-with-trace-refs) option). However, debug builds still expose
more symbols than release builds and code built against a debug build is not
necessarily compatible with a release build.

### 3.3.9. Debug options[Â¶](#debug-options "Link to this heading")

--with-pydebug[Â¶](#cmdoption-with-pydebug "Link to this definition")
:   [Build Python in debug mode](#debug-build): define the `Py_DEBUG`
    macro (disabled by default).

--with-trace-refs[Â¶](#cmdoption-with-trace-refs "Link to this definition")
:   Enable tracing references for debugging purpose (disabled by default).

    Effects:

    * Define the `Py_TRACE_REFS` macro.
    * Add [`sys.getobjects()`](../library/sys.html#sys.getobjects "sys.getobjects") function.
    * Add [`PYTHONDUMPREFS`](cmdline.html#envvar-PYTHONDUMPREFS) environment variable.

    The [`PYTHONDUMPREFS`](cmdline.html#envvar-PYTHONDUMPREFS) environment variable can be used to dump
    objects and reference counts still alive at Python exit.

    [Statically allocated objects](../c-api/typeobj.html#static-types) are not traced.

    Added in version 3.8.

    Changed in version 3.13: This build is now ABI compatible with release build and [debug build](#debug-build).

--with-assertions[Â¶](#cmdoption-with-assertions "Link to this definition")
:   Build with C assertions enabled (default is no): `assert(...);` and
    `_PyObject_ASSERT(...);`.

    If set, the `NDEBUG` macro is not defined in the [`OPT`](#envvar-OPT) compiler
    variable.

    See also the [`--with-pydebug`](#cmdoption-with-pydebug) option ([debug build](#debug-build)) which also enables assertions.

    Added in version 3.6.

--with-valgrind[Â¶](#cmdoption-with-valgrind "Link to this definition")
:   Enable Valgrind support (default is no).

--with-dtrace[Â¶](#cmdoption-with-dtrace "Link to this definition")
:   Enable DTrace support (default is no).

    See [Instrumenting CPython with DTrace and SystemTap](../howto/instrumentation.html#instrumentation).

    Added in version 3.6.

--with-address-sanitizer[Â¶](#cmdoption-with-address-sanitizer "Link to this definition")
:   Enable AddressSanitizer memory error detector, `asan` (default is no).
    To improve ASan detection capabilities you may also want to combine this
    with [`--without-pymalloc`](#cmdoption-without-pymalloc) to disable the specialized small-object
    allocator whose allocations are not tracked by ASan.

    Added in version 3.6.

--with-memory-sanitizer[Â¶](#cmdoption-with-memory-sanitizer "Link to this definition")
:   Enable MemorySanitizer allocation error detector, `msan` (default is no).

    Added in version 3.6.

--with-undefined-behavior-sanitizer[Â¶](#cmdoption-with-undefined-behavior-sanitizer "Link to this definition")
:   Enable UndefinedBehaviorSanitizer undefined behaviour detector, `ubsan`
    (default is no).

    Added in version 3.6.

--with-thread-sanitizer[Â¶](#cmdoption-with-thread-sanitizer "Link to this definition")
:   Enable ThreadSanitizer data race detector, `tsan`
    (default is no).

    Added in version 3.13.

### 3.3.10. Linker options[Â¶](#id13 "Link to this heading")

--enable-shared[Â¶](#cmdoption-enable-shared "Link to this definition")
:   Enable building a shared Python library: `libpython` (default is no).

--without-static-libpython[Â¶](#cmdoption-without-static-libpython "Link to this definition")
:   Do not build `libpythonMAJOR.MINOR.a` and do not install `python.o`
    (built and enabled by default).

    Added in version 3.10.

### 3.3.11. Libraries options[Â¶](#libraries-options "Link to this heading")

--with-libs='lib1 ...'[Â¶](#cmdoption-with-libs "Link to this definition")
:   Link against additional libraries (default is no).

--with-system-expat[Â¶](#cmdoption-with-system-expat "Link to this definition")
:   Build the `pyexpat` module using an installed `expat` library
    (default is no).

--with-system-libmpdec[Â¶](#cmdoption-with-system-libmpdec "Link to this definition")
:   Build the `_decimal` extension module using an installed `mpdecimal`
    library, see the [`decimal`](../library/decimal.html#module-decimal "decimal: Implementation of the General Decimal Arithmetic Specification.") module (default is yes).

    Added in version 3.3.

    Changed in version 3.13: Default to using the installed `mpdecimal` library.

    Changed in version 3.15: A bundled copy of the library will no longer be selected
    implicitly if an installed `mpdecimal` library is not found.
    In Python 3.15 only, it can still be selected explicitly using
    `--with-system-libmpdec=no` or `--without-system-libmpdec`.

    Deprecated since version 3.13, will be removed in version 3.16: A copy of the `mpdecimal` library sources will no longer be distributed
    with Python 3.16.

    See also

    [`LIBMPDEC_CFLAGS`](#cmdoption-arg-LIBMPDEC_CFLAGS) and [`LIBMPDEC_LIBS`](#cmdoption-arg-LIBMPDEC_LIBS).

--with-readline=readline|editline[Â¶](#cmdoption-with-readline "Link to this definition")
:   Designate a backend library for the [`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python.") module.

    * readline: Use readline as the backend.
    * editline: Use editline as the backend.

    Added in version 3.10.

--without-readline[Â¶](#cmdoption-without-readline "Link to this definition")
:   Donât build the [`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python.") module (built by default).

    Donât define the `HAVE_LIBREADLINE` macro.

    Added in version 3.10.

--with-libm=STRING[Â¶](#cmdoption-with-libm "Link to this definition")
:   Override `libm` math library to *STRING* (default is system-dependent).

--with-libc=STRING[Â¶](#cmdoption-with-libc "Link to this definition")
:   Override `libc` C library to *STRING* (default is system-dependent).

--with-openssl=DIR[Â¶](#cmdoption-with-openssl "Link to this definition")
:   Root of the OpenSSL directory.

    Added in version 3.7.

--with-openssl-rpath=[no|auto|DIR][Â¶](#cmdoption-with-openssl-rpath "Link to this definition")
:   Set runtime library directory (rpath) for OpenSSL libraries:

    * `no` (default): donât set rpath;
    * `auto`: auto-detect rpath from [`--with-openssl`](#cmdoption-with-openssl) and
      `pkg-config`;
    * *DIR*: set an explicit rpath.

    Added in version 3.10.

### 3.3.12. Security Options[Â¶](#security-options "Link to this heading")

--with-hash-algorithm=[fnv|siphash13|siphash24][Â¶](#cmdoption-with-hash-algorithm "Link to this definition")
:   Select hash algorithm for use in `Python/pyhash.c`:

    * `siphash13` (default);
    * `siphash24`;
    * `fnv`.

    Added in version 3.4.

    Added in version 3.11: `siphash13` is added and it is the new default.

--with-builtin-hashlib-hashes=md5,sha1,sha256,sha512,sha3,blake2[Â¶](#cmdoption-with-builtin-hashlib-hashes "Link to this definition")
:   Built-in hash modules:

    * `md5`;
    * `sha1`;
    * `sha256`;
    * `sha512`;
    * `sha3` (with shake);
    * `blake2`.

    Added in version 3.9.

--with-ssl-default-suites=[python|openssl|STRING][Â¶](#cmdoption-with-ssl-default-suites "Link to this definition")
:   Override the OpenSSL default cipher suites string:

    * `python` (default): use Pythonâs preferred selection;
    * `openssl`: leave OpenSSLâs defaults untouched;
    * *STRING*: use a custom string

    See the [`ssl`](../library/ssl.html#module-ssl "ssl: TLS/SSL wrapper for socket objects") module.

    Added in version 3.7.

    Changed in version 3.10: The settings `python` and *STRING* also set TLS 1.2 as minimum
    protocol version.

--disable-safety[Â¶](#cmdoption-disable-safety "Link to this definition")
:   Disable compiler options that are [recommended by OpenSSF](https://github.com/ossf/wg-best-practices-os-developers/blob/main/docs/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.md) for security reasons with no performance overhead.
    If this option is not enabled, CPython will be built based on safety compiler options with no slow down.
    When this option is enabled, CPython will not be built with the compiler options listed below.

    The following compiler options are disabled with `--disable-safety`:

    * [-fstack-protector-strong](https://github.com/ossf/wg-best-practices-os-developers/blob/main/docs/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.md#enable-run-time-checks-for-stack-based-buffer-overflows): Enable run-time checks for stack-based buffer overflows.
    * [-Wtrampolines](https://github.com/ossf/wg-best-practices-os-developers/blob/main/docs/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.md#enable-warning-about-trampolines-that-require-executable-stacks): Enable warnings about trampolines that require executable stacks.

    Added in version 3.14.

--enable-slower-safety[Â¶](#cmdoption-enable-slower-safety "Link to this definition")
:   Enable compiler options that are [recommended by OpenSSF](https://github.com/ossf/wg-best-practices-os-developers/blob/main/docs/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.md) for security reasons which require overhead.
    If this option is not enabled, CPython will not be built based on safety compiler options which performance impact.
    When this option is enabled, CPython will be built with the compiler options listed below.

    The following compiler options are enabled with `--enable-slower-safety`:

    * [-D\_FORTIFY\_SOURCE=3](https://github.com/ossf/wg-best-practices-os-developers/blob/main/docs/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.md#fortify-sources-for-unsafe-libc-usage-and-buffer-overflows): Fortify sources with compile- and run-time checks for unsafe libc usage and buffer overflows.

    Added in version 3.14.

### 3.3.13. macOS Options[Â¶](#macos-options "Link to this heading")

See [Mac/README.rst](https://github.com/python/cpython/tree/3.14/Mac/README.rst).

--enable-universalsdk[Â¶](#cmdoption-enable-universalsdk "Link to this definition")

--enable-universalsdk=SDKDIR[Â¶](#cmdoption-0 "Link to this definition")
:   Create a universal binary build. *SDKDIR* specifies which macOS SDK should
    be used to perform the build (default is no).

--enable-framework[Â¶](#cmdoption-enable-framework "Link to this definition")

--enable-framework=INSTALLDIR[Â¶](#cmdoption-1 "Link to this definition")
:   Create a Python.framework rather than a traditional Unix install. Optional
    *INSTALLDIR* specifies the installation path (default is no).

--with-universal-archs=ARCH[Â¶](#cmdoption-with-universal-archs "Link to this definition")
:   Specify the kind of universal binary that should be created. This option is
    only valid when [`--enable-universalsdk`](#cmdoption-enable-universalsdk) is set.

    Options:

    * `universal2` (x86-64 and arm64);
    * `32-bit` (PPC and i386);
    * `64-bit` (PPC64 and x86-64);
    * `3-way` (i386, PPC and x86-64);
    * `intel` (i386 and x86-64);
    * `intel-32` (i386);
    * `intel-64` (x86-64);
    * `all` (PPC, i386, PPC64 and x86-64).

    Note that values for this configuration item are *not* the same as the
    identifiers used for universal binary wheels on macOS. See the Python
    Packaging User Guide for details on the [packaging platform compatibility
    tags used on macOS](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/#macos)

--with-framework-name=FRAMEWORK[Â¶](#cmdoption-with-framework-name "Link to this definition")
:   Specify the name for the python framework on macOS only valid when
    [`--enable-framework`](#cmdoption-enable-framework) is set (default: `Python`).

--with-app-store-compliance[Â¶](#cmdoption-with-app-store-compliance "Link to this definition")

--with-app-store-compliance=PATCH-FILE[Â¶](#cmdoption-2 "Link to this definition")
:   The Python standard library contains strings that are known to trigger
    automated inspection tool errors when submitted for distribution by
    the macOS and iOS App Stores. If enabled, this option will apply the list of
    patches that are known to correct app store compliance. A custom patch
    file can also be specified. This option is disabled by default.

    Added in version 3.13.

### 3.3.14. iOS Options[Â¶](#ios-options "Link to this heading")

See [iOS/README.rst](https://github.com/python/cpython/tree/3.14/iOS/README.rst).

--enable-framework=INSTALLDIR[Â¶](#cmdoption-3 "Link to this definition")
:   Create a Python.framework. Unlike macOS, the *INSTALLDIR* argument
    specifying the installation path is mandatory.

--with-framework-name=FRAMEWORK[Â¶](#cmdoption-4 "Link to this definition")
:   Specify the name for the framework (default: `Python`).

### 3.3.15. Cross Compiling Options[Â¶](#cross-compiling-options "Link to this heading")

Cross compiling, also known as cross building, can be used to build Python
for another CPU architecture or platform. Cross compiling requires a Python
interpreter for the build platform. The version of the build Python must match
the version of the cross compiled host Python.

--build=BUILD[Â¶](#cmdoption-build "Link to this definition")
:   configure for building on BUILD, usually guessed by **config.guess**.

--host=HOST[Â¶](#cmdoption-host "Link to this definition")
:   cross-compile to build programs to run on HOST (target platform)

--with-build-python=path/to/python[Â¶](#cmdoption-with-build-python "Link to this definition")
:   path to build `python` binary for cross compiling

    Added in version 3.11.

CONFIG\_SITE=file[Â¶](#cmdoption-arg-CONFIG_SITE "Link to this definition")
:   An environment variable that points to a file with configure overrides.

    Example *config.site* file:

    ```
    # config.site-aarch64
    ac_cv_buggy_getaddrinfo=no
    ac_cv_file__dev_ptmx=yes
    ac_cv_file__dev_ptc=no
    ```

HOSTRUNNER[Â¶](#cmdoption-arg-HOSTRUNNER "Link to this definition")
:   Program to run CPython for the host platform for cross-compilation.

    Added in version 3.11.

Cross compiling example:

```
CONFIG_SITE=config.site-aarch64 ../configure \
    --build=x86_64-pc-linux-gnu \
    --host=aarch64-unknown-linux-gnu \
    --with-build-python=../x86_64/python
```

## 3.4. Python Build System[Â¶](#python-build-system "Link to this heading")

### 3.4.1. Main files of the build system[Â¶](#main-files-of-the-build-system "Link to this heading")

* `configure.ac` => `configure`;
* `Makefile.pre.in` => `Makefile` (created by `configure`);
* `pyconfig.h` (created by `configure`);
* `Modules/Setup`: C extensions built by the Makefile using
  `Module/makesetup` shell script;

### 3.4.2. Main build steps[Â¶](#main-build-steps "Link to this heading")

* C files (`.c`) are built as object files (`.o`).
* A static `libpython` library (`.a`) is created from objects files.
* `python.o` and the static `libpython` library are linked into the
  final `python` program.
* C extensions are built by the Makefile (see `Modules/Setup`).

### 3.4.3. Main Makefile targets[Â¶](#main-makefile-targets "Link to this heading")

#### 3.4.3.1. make[Â¶](#make "Link to this heading")

For the most part, when rebuilding after editing some code or
refreshing your checkout from upstream, all you need to do is execute
`make`, which (per Makeâs semantics) builds the default target, the
first one defined in the Makefile. By tradition (including in the
CPython project) this is usually the `all` target. The
`configure` script expands an `autoconf` variable,
`@DEF_MAKE_ALL_RULE@` to describe precisely which targets `make
all` will build. The three choices are:

* `profile-opt` (configured with `--enable-optimizations`)
* `build_wasm` (chosen if the host platform matches `wasm32-wasi*` or
  `wasm32-emscripten`)
* `build_all` (configured without explicitly using either of the others)

Depending on the most recent source file changes, Make will rebuild
any targets (object files and executables) deemed out-of-date,
including running `configure` again if necessary. Source/target
dependencies are many and maintained manually however, so Make
sometimes doesnât have all the information necessary to correctly
detect all targets which need to be rebuilt. Depending on which
targets arenât rebuilt, you might experience a number of problems. If
you have build or test problems which you canât otherwise explain,
`make clean && make` should work around most dependency problems, at
the expense of longer build times.

#### 3.4.3.2. make platform[Â¶](#make-platform "Link to this heading")

Build the `python` program, but donât build the standard library
extension modules. This generates a file named `platform` which
contains a single line describing the details of the build platform,
e.g., `macosx-14.3-arm64-3.12` or `linux-x86_64-3.13`.

#### 3.4.3.3. make profile-opt[Â¶](#make-profile-opt "Link to this heading")

Build Python using profile-guided optimization (PGO). You can use the
configure [`--enable-optimizations`](#cmdoption-enable-optimizations) option to make this the
default target of the `make` command (`make all` or just
`make`).

#### 3.4.3.4. make clean[Â¶](#make-clean "Link to this heading")

Remove built files.

#### 3.4.3.5. make distclean[Â¶](#make-distclean "Link to this heading")

In addition to the work done by `make clean`, remove files
created by the configure script. `configure` will have to be run
before building again. [[6]](#id16)

#### 3.4.3.6. make install[Â¶](#make-install "Link to this heading")

Build the `all` target and install Python.

#### 3.4.3.7. make test[Â¶](#make-test "Link to this heading")

Build the `all` target and run the Python test suite with the
`--fast-ci` option without GUI tests. Variables:

* `TESTOPTS`: additional regrtest command-line options.
* `TESTPYTHONOPTS`: additional Python command-line options.
* `TESTTIMEOUT`: timeout in seconds (default: 10 minutes).

#### 3.4.3.8. make ci[Â¶](#make-ci "Link to this heading")

This is similar to `make test`, but uses the `-ugui` to also run GUI tests.

Added in version 3.14.

#### 3.4.3.9. make buildbottest[Â¶](#make-buildbottest "Link to this heading")

This is similar to `make test`, but uses the `--slow-ci`
option and default timeout of 20 minutes, instead of `--fast-ci` option.

#### 3.4.3.10. make regen-all[Â¶](#make-regen-all "Link to this heading")

Regenerate (almost) all generated files. These include (but are not
limited to) bytecode cases, and parser generator file.
`make regen-stdlib-module-names` and `autoconf` must be run
separately for the remaining [generated files](#generated-files).

### 3.4.4. C extensions[Â¶](#c-extensions "Link to this heading")

Some C extensions are built as built-in modules, like the `sys` module.
They are built with the `Py_BUILD_CORE_BUILTIN` macro defined.
Built-in modules have no `__file__` attribute:

```
>>> import sys
>>> sys
<module 'sys' (built-in)>
>>> sys.__file__
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: module 'sys' has no attribute '__file__'
```

Other C extensions are built as dynamic libraries, like the `_asyncio` module.
They are built with the `Py_BUILD_CORE_MODULE` macro defined.
Example on Linux x86-64:

```
>>> import _asyncio
>>> _asyncio
<module '_asyncio' from '/usr/lib64/python3.9/lib-dynload/_asyncio.cpython-39-x86_64-linux-gnu.so'>
>>> _asyncio.__file__
'/usr/lib64/python3.9/lib-dynload/_asyncio.cpython-39-x86_64-linux-gnu.so'
```

`Modules/Setup` is used to generate Makefile targets to build C extensions.
At the beginning of the files, C extensions are built as built-in modules.
Extensions defined after the `*shared*` marker are built as dynamic libraries.

The `PyAPI_FUNC()`, `PyAPI_DATA()` and
[`PyMODINIT_FUNC`](../c-api/extension-modules.html#c.PyMODINIT_FUNC "PyMODINIT_FUNC") macros of `Include/exports.h` are defined
differently depending if the `Py_BUILD_CORE_MODULE` macro is defined:

* Use `Py_EXPORTED_SYMBOL` if the `Py_BUILD_CORE_MODULE` is defined
* Use `Py_IMPORTED_SYMBOL` otherwise.

If the `Py_BUILD_CORE_BUILTIN` macro is used by mistake on a C extension
built as a shared library, its `PyInit_xxx()` function is not exported,
causing an [`ImportError`](../library/exceptions.html#ImportError "ImportError") on import.

## 3.5. Compiler and linker flags[Â¶](#compiler-and-linker-flags "Link to this heading")

Options set by the `./configure` script and environment variables and used by
`Makefile`.

### 3.5.1. Preprocessor flags[Â¶](#preprocessor-flags "Link to this heading")

CONFIGURE\_CPPFLAGS[Â¶](#envvar-CONFIGURE_CPPFLAGS "Link to this definition")
:   Value of [`CPPFLAGS`](#envvar-CPPFLAGS) variable passed to the `./configure` script.

    Added in version 3.6.

CPPFLAGS[Â¶](#envvar-CPPFLAGS "Link to this definition")
:   (Objective) C/C++ preprocessor flags, e.g. `-Iinclude_dir` if you have
    headers in a nonstandard directory *include\_dir*.

    Both [`CPPFLAGS`](#envvar-CPPFLAGS) and [`LDFLAGS`](#envvar-LDFLAGS) need to contain the shellâs
    value to be able to build extension modules using the
    directories specified in the environment variables.

BASECPPFLAGS[Â¶](#envvar-BASECPPFLAGS "Link to this definition")
:   Added in version 3.4.

PY\_CPPFLAGS[Â¶](#envvar-PY_CPPFLAGS "Link to this definition")
:   Extra preprocessor flags added for building the interpreter object files.

    Default: `$(BASECPPFLAGS) -I. -I$(srcdir)/Include $(CONFIGURE_CPPFLAGS) $(CPPFLAGS)`.

    Added in version 3.2.

### 3.5.2. Compiler flags[Â¶](#compiler-flags "Link to this heading")

CC[Â¶](#envvar-CC "Link to this definition")
:   C compiler command.

    Example: `gcc -pthread`.

CXX[Â¶](#envvar-CXX "Link to this definition")
:   C++ compiler command.

    Example: `g++ -pthread`.

CFLAGS[Â¶](#envvar-CFLAGS "Link to this definition")
:   C compiler flags.

CFLAGS\_NODIST[Â¶](#envvar-CFLAGS_NODIST "Link to this definition")
:   [`CFLAGS_NODIST`](#envvar-CFLAGS_NODIST) is used for building the interpreter and stdlib C
    extensions. Use it when a compiler flag should *not* be part of
    [`CFLAGS`](#envvar-CFLAGS) once Python is installed ([gh-65320](https://github.com/python/cpython/issues/65320)).

    In particular, [`CFLAGS`](#envvar-CFLAGS) should not contain:

    * the compiler flag `-I` (for setting the search path for include files).
      The `-I` flags are processed from left to right, and any flags in
      [`CFLAGS`](#envvar-CFLAGS) would take precedence over user- and package-supplied `-I`
      flags.
    * hardening flags such as `-Werror` because distributions cannot control
      whether packages installed by users conform to such heightened
      standards.

    Added in version 3.5.

COMPILEALL\_OPTS[Â¶](#envvar-COMPILEALL_OPTS "Link to this definition")
:   Options passed to the [`compileall`](../library/compileall.html#module-compileall "compileall: Tools for byte-compiling all Python source files in a directory tree.") command line when building PYC files
    in `make install`. Default: `-j0`.

    Added in version 3.12.

EXTRA\_CFLAGS[Â¶](#envvar-EXTRA_CFLAGS "Link to this definition")
:   Extra C compiler flags.

CONFIGURE\_CFLAGS[Â¶](#envvar-CONFIGURE_CFLAGS "Link to this definition")
:   Value of [`CFLAGS`](#envvar-CFLAGS) variable passed to the `./configure`
    script.

    Added in version 3.2.

CONFIGURE\_CFLAGS\_NODIST[Â¶](#envvar-CONFIGURE_CFLAGS_NODIST "Link to this definition")
:   Value of [`CFLAGS_NODIST`](#envvar-CFLAGS_NODIST) variable passed to the `./configure`
    script.

    Added in version 3.5.

BASECFLAGS[Â¶](#envvar-BASECFLAGS "Link to this definition")
:   Base compiler flags.

OPT[Â¶](#envvar-OPT "Link to this definition")
:   Optimization flags.

CFLAGS\_ALIASING[Â¶](#envvar-CFLAGS_ALIASING "Link to this definition")
:   Strict or non-strict aliasing flags used to compile `Python/dtoa.c`.

    Added in version 3.7.

CFLAGS\_CEVAL[Â¶](#envvar-CFLAGS_CEVAL "Link to this definition")
:   Flags used to compile `Python/ceval.c`.

    Added in version 3.14.5.

CCSHARED[Â¶](#envvar-CCSHARED "Link to this definition")
:   Compiler flags used to build a shared library.

    For example, `-fPIC` is used on Linux and on BSD.

CFLAGSFORSHARED[Â¶](#envvar-CFLAGSFORSHARED "Link to this definition")
:   Extra C flags added for building the interpreter object files.

    Default: `$(CCSHARED)` when [`--enable-shared`](#cmdoption-enable-shared) is used, or an empty
    string otherwise.

PY\_CFLAGS[Â¶](#envvar-PY_CFLAGS "Link to this definition")
:   Default: `$(BASECFLAGS) $(OPT) $(CONFIGURE_CFLAGS) $(CFLAGS) $(EXTRA_CFLAGS)`.

PY\_CFLAGS\_NODIST[Â¶](#envvar-PY_CFLAGS_NODIST "Link to this definition")
:   Default: `$(CONFIGURE_CFLAGS_NODIST) $(CFLAGS_NODIST) -I$(srcdir)/Include/internal`.

    Added in version 3.5.

PY\_STDMODULE\_CFLAGS[Â¶](#envvar-PY_STDMODULE_CFLAGS "Link to this definition")
:   C flags used for building the interpreter object files.

    Default: `$(PY_CFLAGS) $(PY_CFLAGS_NODIST) $(PY_CPPFLAGS) $(CFLAGSFORSHARED)`.

    Added in version 3.7.

PY\_CORE\_CFLAGS[Â¶](#envvar-PY_CORE_CFLAGS "Link to this definition")
:   Default: `$(PY_STDMODULE_CFLAGS) -DPy_BUILD_CORE`.

    Added in version 3.2.

PY\_BUILTIN\_MODULE\_CFLAGS[Â¶](#envvar-PY_BUILTIN_MODULE_CFLAGS "Link to this definition")
:   Compiler flags to build a standard library extension module as a built-in
    module, like the [`posix`](../library/posix.html#module-posix "posix: The most common POSIX system calls (normally used via module os).") module.

    Default: `$(PY_STDMODULE_CFLAGS) -DPy_BUILD_CORE_BUILTIN`.

    Added in version 3.8.

PURIFY[Â¶](#envvar-PURIFY "Link to this definition")
:   Purify command. Purify is a memory debugger program.

    Default: empty string (not used).

### 3.5.3. Linker flags[Â¶](#linker-flags "Link to this heading")

LINKCC[Â¶](#envvar-LINKCC "Link to this definition")
:   Linker command used to build programs like `python` and `_testembed`.

    Default: `$(PURIFY) $(CC)`.

CONFIGURE\_LDFLAGS[Â¶](#envvar-CONFIGURE_LDFLAGS "Link to this definition")
:   Value of [`LDFLAGS`](#envvar-LDFLAGS) variable passed to the `./configure` script.

    Avoid assigning [`CFLAGS`](#envvar-CFLAGS), [`LDFLAGS`](#envvar-LDFLAGS), etc. so users can use
    them on the command line to append to these values without stomping the
    pre-set values.

    Added in version 3.2.

LDFLAGS\_NODIST[Â¶](#envvar-LDFLAGS_NODIST "Link to this definition")
:   [`LDFLAGS_NODIST`](#envvar-LDFLAGS_NODIST) is used in the same manner as
    [`CFLAGS_NODIST`](#envvar-CFLAGS_NODIST). Use it when a linker flag should *not* be part of
    [`LDFLAGS`](#envvar-LDFLAGS) once Python is installed ([gh-65320](https://github.com/python/cpython/issues/65320)).

    In particular, [`LDFLAGS`](#envvar-LDFLAGS) should not contain:

    * the compiler flag `-L` (for setting the search path for libraries).
      The `-L` flags are processed from left to right, and any flags in
      [`LDFLAGS`](#envvar-LDFLAGS) would take precedence over user- and package-supplied `-L`
      flags.

CONFIGURE\_LDFLAGS\_NODIST[Â¶](#envvar-CONFIGURE_LDFLAGS_NODIST "Link to this definition")
:   Value of [`LDFLAGS_NODIST`](#envvar-LDFLAGS_NODIST) variable passed to the `./configure`
    script.

    Added in version 3.8.

LDFLAGS[Â¶](#envvar-LDFLAGS "Link to this definition")
:   Linker flags, e.g. `-Llib_dir` if you have libraries in a nonstandard
    directory *lib\_dir*.

    Both [`CPPFLAGS`](#envvar-CPPFLAGS) and [`LDFLAGS`](#envvar-LDFLAGS) need to contain the shellâs
    value to be able to build extension modules using the
    directories specified in the environment variables.

LIBS[Â¶](#envvar-LIBS "Link to this definition")
:   Linker flags to pass libraries to the linker when linking the Python
    executable.

    Example: `-lrt`.

LDSHARED[Â¶](#envvar-LDSHARED "Link to this definition")
:   Command to build a shared library.

    Default: `@LDSHARED@ $(PY_LDFLAGS)`.

BLDSHARED[Â¶](#envvar-BLDSHARED "Link to this definition")
:   Command to build `libpython` shared library.

    Default: `@BLDSHARED@ $(PY_CORE_LDFLAGS)`.

PY\_LDFLAGS[Â¶](#envvar-PY_LDFLAGS "Link to this definition")
:   Default: `$(CONFIGURE_LDFLAGS) $(LDFLAGS)`.

PY\_LDFLAGS\_NODIST[Â¶](#envvar-PY_LDFLAGS_NODIST "Link to this definition")
:   Default: `$(CONFIGURE_LDFLAGS_NODIST) $(LDFLAGS_NODIST)`.

    Added in version 3.8.

PY\_CORE\_LDFLAGS[Â¶](#envvar-PY_CORE_LDFLAGS "Link to this definition")
:   Linker flags used for building the interpreter object files.

    Added in version 3.8.

Footnotes

[[6](#id14)]

`git clean -fdx` is an even more extreme way to âcleanâ your
checkout. It removes all files not known to Git.
When bug hunting using `git bisect`, this is
[recommended between probes](https://github.com/python/cpython/issues/114505#issuecomment-1907021718)
to guarantee a completely clean build. **Use with care**, as it
will delete all files not checked into Git, including your
new, uncommitted work.