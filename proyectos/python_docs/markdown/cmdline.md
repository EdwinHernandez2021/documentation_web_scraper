# 1. Command line and environment[Â¶](#command-line-and-environment "Link to this heading")

The CPython interpreter scans the command line and the environment for various
settings.

**CPython implementation detail:** Other implementationsâ command line schemes may differ. See
[Alternate Implementations](../reference/introduction.html#implementations) for further resources.

## 1.1. Command line[Â¶](#command-line "Link to this heading")

When invoking Python, you may specify any of these options:

```
python [-bBdEhiIOPqRsSuvVWx?] [-c command | -m module-name | script | - ] [args]
```

The most common use case is, of course, a simple invocation of a script:

```
python myscript.py
```

### 1.1.1. Interface options[Â¶](#interface-options "Link to this heading")

The interpreter interface resembles that of the UNIX shell, but provides some
additional methods of invocation:

* When called with standard input connected to a tty device, it prompts for
  commands and executes them until an EOF (an end-of-file character, you can
  produce that with `Ctrl`-`D` on UNIX or `Ctrl`-`Z,` `Enter` on Windows) is read.
  For more on interactive mode, see [Interactive Mode](../tutorial/appendix.html#tut-interac).
* When called with a file name argument or with a file as standard input, it
  reads and executes a script from that file.
* When called with a directory name argument, it reads and executes an
  appropriately named script from that directory.
* When called with `-c command`, it executes the Python statement(s) given as
  *command*. Here *command* may contain multiple statements separated by
  newlines. Leading whitespace is significant in Python statements!
* When called with `-m module-name`, the given module is located on the
  Python module path and executed as a script.

In non-interactive mode, the entire input is parsed before it is executed.

An interface option terminates the list of options consumed by the interpreter,
all consecutive arguments will end up in [`sys.argv`](../library/sys.html#sys.argv "sys.argv") â note that the first
element, subscript zero (`sys.argv[0]`), is a string reflecting the programâs
source.

-c <command>[Â¶](#cmdoption-c "Link to this definition")
:   Execute the Python code in *command*. *command* can be one or more
    statements separated by newlines, with significant leading whitespace as in
    normal module code.

    If this option is given, the first element of [`sys.argv`](../library/sys.html#sys.argv "sys.argv") will be
    `"-c"` and the current directory will be added to the start of
    [`sys.path`](../library/sys.html#sys.path "sys.path") (allowing modules in that directory to be imported as top
    level modules).

    Raises an [auditing event](../library/sys.html#auditing) `cpython.run_command` with argument `command`.

    Changed in version 3.14: *command* is automatically dedented before execution.

-m <module-name>[Â¶](#cmdoption-m "Link to this definition")
:   Search [`sys.path`](../library/sys.html#sys.path "sys.path") for the named module and execute its contents as
    the [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") module.

    Since the argument is a *module* name, you must not give a file extension
    (`.py`). The module name should be a valid absolute Python module name, but
    the implementation may not always enforce this (e.g. it may allow you to
    use a name that includes a hyphen).

    Package names (including namespace packages) are also permitted. When a
    package name is supplied instead
    of a normal module, the interpreter will execute `<pkg>.__main__` as
    the main module. This behaviour is deliberately similar to the handling
    of directories and zipfiles that are passed to the interpreter as the
    script argument.

    Note

    This option cannot be used with built-in modules and extension modules
    written in C, since they do not have Python module files. However, it
    can still be used for precompiled modules, even if the original source
    file is not available.

    If this option is given, the first element of [`sys.argv`](../library/sys.html#sys.argv "sys.argv") will be the
    full path to the module file (while the module file is being located, the
    first element will be set to `"-m"`). As with the [`-c`](#cmdoption-c) option,
    the current directory will be added to the start of [`sys.path`](../library/sys.html#sys.path "sys.path").

    [`-I`](#cmdoption-I) option can be used to run the script in isolated mode where
    [`sys.path`](../library/sys.html#sys.path "sys.path") contains neither the current directory nor the userâs
    site-packages directory. All `PYTHON*` environment variables are
    ignored, too.

    Many standard library modules contain code that is invoked on their execution
    as a script. An example is the [`timeit`](../library/timeit.html#module-timeit "timeit: Measure the execution time of small code snippets.") module:

    ```
    python -m timeit -s "setup here" "benchmarked code here"
    python -m timeit -h # for details
    ```

    Raises an [auditing event](../library/sys.html#auditing) `cpython.run_module` with argument `module-name`.

    See also

    [`runpy.run_module()`](../library/runpy.html#runpy.run_module "runpy.run_module")
    :   Equivalent functionality directly available to Python code

    [**PEP 338**](https://peps.python.org/pep-0338/) â Executing modules as scripts

    Changed in version 3.1: Supply the package name to run a `__main__` submodule.

    Changed in version 3.4: namespace packages are also supported

-
:   Read commands from standard input ([`sys.stdin`](../library/sys.html#sys.stdin "sys.stdin")). If standard input is
    a terminal, [`-i`](#cmdoption-i) is implied.

    If this option is given, the first element of [`sys.argv`](../library/sys.html#sys.argv "sys.argv") will be
    `"-"` and the current directory will be added to the start of
    [`sys.path`](../library/sys.html#sys.path "sys.path").

    Raises an [auditing event](../library/sys.html#auditing) `cpython.run_stdin` with no arguments.

<script>
:   Execute the Python code contained in *script*, which must be a filesystem
    path (absolute or relative) referring to either a Python file, a directory
    containing a `__main__.py` file, or a zipfile containing a
    `__main__.py` file.

    If this option is given, the first element of [`sys.argv`](../library/sys.html#sys.argv "sys.argv") will be the
    script name as given on the command line.

    If the script name refers directly to a Python file, the directory
    containing that file is added to the start of [`sys.path`](../library/sys.html#sys.path "sys.path"), and the
    file is executed as the [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") module.

    If the script name refers to a directory or zipfile, the script name is
    added to the start of [`sys.path`](../library/sys.html#sys.path "sys.path") and the `__main__.py` file in
    that location is executed as the [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") module.

    [`-I`](#cmdoption-I) option can be used to run the script in isolated mode where
    [`sys.path`](../library/sys.html#sys.path "sys.path") contains neither the scriptâs directory nor the userâs
    site-packages directory. All `PYTHON*` environment variables are
    ignored, too.

    Raises an [auditing event](../library/sys.html#auditing) `cpython.run_file` with argument `filename`.

    See also

    [`runpy.run_path()`](../library/runpy.html#runpy.run_path "runpy.run_path")
    :   Equivalent functionality directly available to Python code

If no interface option is given, [`-i`](#cmdoption-i) is implied, `sys.argv[0]` is
an empty string (`""`) and the current directory will be added to the
start of [`sys.path`](../library/sys.html#sys.path "sys.path"). Also, tab-completion and history editing is
automatically enabled, if available on your platform (see
[Readline configuration](../library/site.html#rlcompleter-config)).

See also

[Invoking the Interpreter](../tutorial/interpreter.html#tut-invoking)

Changed in version 3.4: Automatic enabling of tab-completion and history editing.

### 1.1.2. Generic options[Â¶](#generic-options "Link to this heading")

-?[Â¶](#cmdoption-0 "Link to this definition")

-h[Â¶](#cmdoption-h "Link to this definition")

--help[Â¶](#cmdoption-help "Link to this definition")
:   Print a short description of all command line options and corresponding
    environment variables and exit.

--help-env[Â¶](#cmdoption-help-env "Link to this definition")
:   Print a short description of Python-specific environment variables
    and exit.

    Added in version 3.11.

--help-xoptions[Â¶](#cmdoption-help-xoptions "Link to this definition")
:   Print a description of implementation-specific [`-X`](#cmdoption-X) options
    and exit.

    Added in version 3.11.

--help-all[Â¶](#cmdoption-help-all "Link to this definition")
:   Print complete usage information and exit.

    Added in version 3.11.

-V[Â¶](#cmdoption-V "Link to this definition")

--version[Â¶](#cmdoption-version "Link to this definition")
:   Print the Python version number and exit. Example output could be:

    ```
    Python 3.8.0b2+
    ```

    When given twice, print more information about the build, like:

    ```
    Python 3.8.0b2+ (3.8:0c076caaa8, Apr 20 2019, 21:55:00)
    [GCC 6.2.0 20161005]
    ```

    Added in version 3.6: The `-VV` option.

### 1.1.3. Miscellaneous options[Â¶](#miscellaneous-options "Link to this heading")

-b[Â¶](#cmdoption-b "Link to this definition")
:   Issue a warning when converting [`bytes`](../library/stdtypes.html#bytes "bytes") or [`bytearray`](../library/stdtypes.html#bytearray "bytearray") to
    [`str`](../library/stdtypes.html#str "str") without specifying encoding or comparing `bytes` or
    `bytearray` with `str` or `bytes` with [`int`](../library/functions.html#int "int").
    Issue an error when the option is given twice (`-bb`).

    Changed in version 3.5: Affects also comparisons of [`bytes`](../library/stdtypes.html#bytes "bytes") with [`int`](../library/functions.html#int "int").

-B[Â¶](#cmdoption-B "Link to this definition")
:   If given, Python wonât try to write `.pyc` files on the
    import of source modules. See also [`PYTHONDONTWRITEBYTECODE`](#envvar-PYTHONDONTWRITEBYTECODE).

--check-hash-based-pycs default|always|never[Â¶](#cmdoption-check-hash-based-pycs "Link to this definition")
:   Control the validation behavior of hash-based `.pyc` files. See
    [Cached bytecode invalidation](../reference/import.html#pyc-invalidation). When set to `default`, checked and unchecked
    hash-based bytecode cache files are validated according to their default
    semantics. When set to `always`, all hash-based `.pyc` files, whether
    checked or unchecked, are validated against their corresponding source
    file. When set to `never`, hash-based `.pyc` files are not validated
    against their corresponding source files.

    The semantics of timestamp-based `.pyc` files are unaffected by this
    option.

-d[Â¶](#cmdoption-d "Link to this definition")
:   Turn on parser debugging output (for expert only).
    See also the [`PYTHONDEBUG`](#envvar-PYTHONDEBUG) environment variable.

    This option requires a [debug build of Python](configure.html#debug-build), otherwise
    itâs ignored.

-E[Â¶](#cmdoption-E "Link to this definition")
:   Ignore all `PYTHON*` environment variables, e.g.
    [`PYTHONPATH`](#envvar-PYTHONPATH) and [`PYTHONHOME`](#envvar-PYTHONHOME), that might be set.

    See also the [`-P`](#cmdoption-P) and [`-I`](#cmdoption-I) (isolated) options.

-i[Â¶](#cmdoption-i "Link to this definition")
:   Enter interactive mode after execution.

    Using the [`-i`](#cmdoption-i) option will enter interactive mode in any of the following circumstances:

    * When a script is passed as first argument
    * When the [`-c`](#cmdoption-c) option is used
    * When the [`-m`](#cmdoption-m) option is used

    Interactive mode will start even when [`sys.stdin`](../library/sys.html#sys.stdin "sys.stdin") does not appear to be a terminal. The
    [`PYTHONSTARTUP`](#envvar-PYTHONSTARTUP) file is not read.

    This can be useful to inspect global variables or a stack trace when a script
    raises an exception. See also [`PYTHONINSPECT`](#envvar-PYTHONINSPECT).

-I[Â¶](#cmdoption-I "Link to this definition")
:   Run Python in isolated mode. This also implies [`-E`](#cmdoption-E), [`-P`](#cmdoption-P)
    and [`-s`](#cmdoption-s) options.

    In isolated mode [`sys.path`](../library/sys.html#sys.path "sys.path") contains neither the scriptâs directory nor
    the userâs site-packages directory. All `PYTHON*` environment
    variables are ignored, too. Further restrictions may be imposed to prevent
    the user from injecting malicious code.

    Added in version 3.4.

-O[Â¶](#cmdoption-O "Link to this definition")
:   Remove assert statements and any code conditional on the value of
    [`__debug__`](../library/constants.html#debug__ "__debug__"). Augment the filename for compiled
    ([bytecode](../glossary.html#term-bytecode)) files by adding `.opt-1` before the `.pyc`
    extension (see [**PEP 488**](https://peps.python.org/pep-0488/)). See also [`PYTHONOPTIMIZE`](#envvar-PYTHONOPTIMIZE).

    Changed in version 3.5: Modify `.pyc` filenames according to [**PEP 488**](https://peps.python.org/pep-0488/).

-OO[Â¶](#cmdoption-OO "Link to this definition")
:   Do [`-O`](#cmdoption-O) and also discard docstrings. Augment the filename
    for compiled ([bytecode](../glossary.html#term-bytecode)) files by adding `.opt-2` before the
    `.pyc` extension (see [**PEP 488**](https://peps.python.org/pep-0488/)).

    Changed in version 3.5: Modify `.pyc` filenames according to [**PEP 488**](https://peps.python.org/pep-0488/).

-P[Â¶](#cmdoption-P "Link to this definition")
:   Donât prepend a potentially unsafe path to [`sys.path`](../library/sys.html#sys.path "sys.path"):

    * `python -m module` command line: Donât prepend the current working
      directory.
    * `python script.py` command line: Donât prepend the scriptâs directory.
      If itâs a symbolic link, resolve symbolic links.
    * `python -c code` and `python` (REPL) command lines: Donât prepend an
      empty string, which means the current working directory.

    See also the [`PYTHONSAFEPATH`](#envvar-PYTHONSAFEPATH) environment variable, and [`-E`](#cmdoption-E)
    and [`-I`](#cmdoption-I) (isolated) options.

    Added in version 3.11.

-q[Â¶](#cmdoption-q "Link to this definition")
:   Donât display the copyright and version messages even in interactive mode.

    Added in version 3.2.

-R[Â¶](#cmdoption-R "Link to this definition")
:   Turn on hash randomization. This option only has an effect if the
    [`PYTHONHASHSEED`](#envvar-PYTHONHASHSEED) environment variable is set to anything other
    than `random`, since hash randomization is enabled by default.

    On previous versions of Python, this option turns on hash randomization,
    so that the [`__hash__()`](../reference/datamodel.html#object.__hash__ "object.__hash__") values of str and bytes objects
    are âsaltedâ with an unpredictable random value. Although they remain
    constant within an individual Python process, they are not predictable
    between repeated invocations of Python.

    Hash randomization is intended to provide protection against a
    denial-of-service caused by carefully chosen inputs that exploit the worst
    case performance of a dict construction, *O*(*n*2) complexity. See
    <https://ocert.org/advisories/ocert-2011-003.html> for details.

    [`PYTHONHASHSEED`](#envvar-PYTHONHASHSEED) allows you to set a fixed value for the hash
    seed secret.

    Added in version 3.2.3.

    Changed in version 3.7: The option is no longer ignored.

-s[Â¶](#cmdoption-s "Link to this definition")
:   Donât add the [`user site-packages directory`](../library/site.html#site.USER_SITE "site.USER_SITE") to
    [`sys.path`](../library/sys.html#sys.path "sys.path").

    See also [`PYTHONNOUSERSITE`](#envvar-PYTHONNOUSERSITE).

    See also

    [**PEP 370**](https://peps.python.org/pep-0370/) â Per user site-packages directory

-S[Â¶](#cmdoption-S "Link to this definition")
:   Disable the import of the module [`site`](../library/site.html#module-site "site: Module responsible for site-specific configuration.") and the site-dependent
    manipulations of [`sys.path`](../library/sys.html#sys.path "sys.path") that it entails. Also disable these
    manipulations if `site` is explicitly imported later (call
    [`site.main()`](../library/site.html#site.main "site.main") if you want them to be triggered).

-u[Â¶](#cmdoption-u "Link to this definition")
:   Force the stdout and stderr streams to be unbuffered. This option has no
    effect on the stdin stream.

    See also [`PYTHONUNBUFFERED`](#envvar-PYTHONUNBUFFERED).

    Changed in version 3.7: The text layer of the stdout and stderr streams now is unbuffered.

-v[Â¶](#cmdoption-v "Link to this definition")
:   Print a message each time a module is initialized, showing the place
    (filename or built-in module) from which it is loaded. When given twice
    (`-vv`), print a message for each file that is checked for when
    searching for a module. Also provides information on module cleanup at exit.

    Changed in version 3.10: The [`site`](../library/site.html#module-site "site: Module responsible for site-specific configuration.") module reports the site-specific paths
    and `.pth` files being processed.

    See also [`PYTHONVERBOSE`](#envvar-PYTHONVERBOSE).

-W arg[Â¶](#cmdoption-W "Link to this definition")
:   Warning control. Pythonâs warning machinery by default prints warning
    messages to [`sys.stderr`](../library/sys.html#sys.stderr "sys.stderr").

    The simplest settings apply a particular action unconditionally to all
    warnings emitted by a process (even those that are otherwise ignored by
    default):

    ```
    -Wdefault  # Warn once per call location
    -Werror    # Convert to exceptions
    -Walways   # Warn every time
    -Wall      # Same as -Walways
    -Wmodule   # Warn once per calling module
    -Wonce     # Warn once per Python process
    -Wignore   # Never warn
    ```

    The action names can be abbreviated as desired and the interpreter will
    resolve them to the appropriate action name. For example, `-Wi` is the
    same as `-Wignore`.

    The full form of argument is:

    ```
    action:message:category:module:lineno
    ```

    Empty fields match all values; trailing empty fields may be omitted. For
    example `-W ignore::DeprecationWarning` ignores all DeprecationWarning
    warnings.

    The *action* field is as explained above but only applies to warnings that
    match the remaining fields.

    The *message* field must match the whole warning message; this match is
    case-insensitive.

    The *category* field matches the warning category
    (ex: `DeprecationWarning`). This must be a class name; the match test
    whether the actual warning category of the message is a subclass of the
    specified warning category.

    The *module* field matches the (fully qualified) module name; this match is
    case-sensitive.

    The *lineno* field matches the line number, where zero matches all line
    numbers and is thus equivalent to an omitted line number.

    Multiple [`-W`](#cmdoption-W) options can be given; when a warning matches more than
    one option, the action for the last matching option is performed. Invalid
    `-W` options are ignored (though, a warning message is printed about
    invalid options when the first warning is issued).

    Warnings can also be controlled using the [`PYTHONWARNINGS`](#envvar-PYTHONWARNINGS)
    environment variable and from within a Python program using the
    [`warnings`](../library/warnings.html#module-warnings "warnings: Issue warning messages and control their disposition.") module. For example, the [`warnings.filterwarnings()`](../library/warnings.html#warnings.filterwarnings "warnings.filterwarnings")
    function can be used to use a regular expression on the warning message.

    See [The Warnings Filter](../library/warnings.html#warning-filter) and [Describing Warning Filters](../library/warnings.html#describing-warning-filters) for more
    details.

-x[Â¶](#cmdoption-x "Link to this definition")
:   Skip the first line of the source, allowing use of non-Unix forms of
    `#!cmd`. This is intended for a DOS specific hack only.

-X[Â¶](#cmdoption-X "Link to this definition")
:   Reserved for various implementation-specific options. CPython currently
    defines the following possible values:

    * `-X faulthandler` to enable [`faulthandler`](../library/faulthandler.html#module-faulthandler "faulthandler: Dump the Python traceback.").
      See also [`PYTHONFAULTHANDLER`](#envvar-PYTHONFAULTHANDLER).

      Added in version 3.3.
    * `-X showrefcount` to output the total reference count and number of used
      memory blocks when the program finishes or after each statement in the
      interactive interpreter. This only works on [debug builds](configure.html#debug-build).

      Added in version 3.4.
    * `-X tracemalloc` to start tracing Python memory allocations using the
      [`tracemalloc`](../library/tracemalloc.html#module-tracemalloc "tracemalloc: Trace memory allocations.") module. By default, only the most recent frame is
      stored in a traceback of a trace. Use `-X tracemalloc=NFRAME` to start
      tracing with a traceback limit of *NFRAME* frames.
      See [`tracemalloc.start()`](../library/tracemalloc.html#tracemalloc.start "tracemalloc.start") and [`PYTHONTRACEMALLOC`](#envvar-PYTHONTRACEMALLOC)
      for more information.

      Added in version 3.4.
    * `-X int_max_str_digits` configures the [integer string conversion
      length limitation](../library/stdtypes.html#int-max-str-digits). See also
      [`PYTHONINTMAXSTRDIGITS`](#envvar-PYTHONINTMAXSTRDIGITS).

      Added in version 3.11.
    * `-X importtime` to show how long each import takes. It shows module
      name, cumulative time (including nested imports) and self time (excluding
      nested imports). Note that its output may be broken in multi-threaded
      application. Typical usage is `python -X importtime -c 'import asyncio'`.

      `-X importtime=2` enables additional output that indicates when an
      imported module has already been loaded. In such cases, the string
      `cached` will be printed in both time columns.

      See also [`PYTHONPROFILEIMPORTTIME`](#envvar-PYTHONPROFILEIMPORTTIME).

      Added in version 3.7.

      Changed in version 3.14: Added `-X importtime=2` to also trace imports of loaded modules,
      and reserved values other than `1` and `2` for future use.
    * `-X dev`: enable [Python Development Mode](../library/devmode.html#devmode), introducing
      additional runtime checks that are too expensive to be enabled by
      default. See also [`PYTHONDEVMODE`](#envvar-PYTHONDEVMODE).

      Added in version 3.7.
    * `-X utf8` enables the [Python UTF-8 Mode](../library/os.html#utf8-mode).
      `-X utf8=0` explicitly disables [Python UTF-8 Mode](../library/os.html#utf8-mode)
      (even when it would otherwise activate automatically).
      See also [`PYTHONUTF8`](#envvar-PYTHONUTF8).

      Added in version 3.7.
    * `-X pycache_prefix=PATH` enables writing `.pyc` files to a parallel
      tree rooted at the given directory instead of to the code tree. See also
      [`PYTHONPYCACHEPREFIX`](#envvar-PYTHONPYCACHEPREFIX).

      Added in version 3.8.
    * `-X warn_default_encoding` issues a [`EncodingWarning`](../library/exceptions.html#EncodingWarning "EncodingWarning") when the
      locale-specific default encoding is used for opening files.
      See also [`PYTHONWARNDEFAULTENCODING`](#envvar-PYTHONWARNDEFAULTENCODING).

      Added in version 3.10.
    * `-X no_debug_ranges` disables the inclusion of the tables mapping extra
      location information (end line, start column offset and end column offset)
      to every instruction in code objects. This is useful when smaller code
      objects and pyc files are desired as well as suppressing the extra visual
      location indicators when the interpreter displays tracebacks. See also
      [`PYTHONNODEBUGRANGES`](#envvar-PYTHONNODEBUGRANGES).

      Added in version 3.11.
    * `-X frozen_modules` determines whether or not frozen modules are
      ignored by the import machinery. A value of `on` means they get
      imported and `off` means they are ignored. The default is `on`
      if this is an installed Python (the normal case). If itâs under
      development (running from the source tree) then the default is `off`.
      Note that the `importlib_bootstrap` and
      `importlib_bootstrap_external` frozen modules are always used, even
      if this flag is set to `off`. See also [`PYTHON_FROZEN_MODULES`](#envvar-PYTHON_FROZEN_MODULES).

      Added in version 3.11.
    * `-X perf` enables support for the Linux `perf` profiler.
      When this option is provided, the `perf` profiler will be able to
      report Python calls. This option is only available on some platforms and
      will do nothing if is not supported on the current system. The default value
      is âoffâ. See also [`PYTHONPERFSUPPORT`](#envvar-PYTHONPERFSUPPORT) and [Python support for the Linux perf profiler](../howto/perf_profiling.html#perf-profiling).

      Added in version 3.12.
    * `-X perf_jit` enables support for the Linux `perf` profiler with DWARF
      support. When this option is provided, the `perf` profiler will be able
      to report Python calls using DWARF information. This option is only available on
      some platforms and will do nothing if is not supported on the current
      system. The default value is âoffâ. See also [`PYTHON_PERF_JIT_SUPPORT`](#envvar-PYTHON_PERF_JIT_SUPPORT)
      and [Python support for the Linux perf profiler](../howto/perf_profiling.html#perf-profiling).

      Added in version 3.13.
    * `-X disable_remote_debug` disables the remote debugging support as described
      in [**PEP 768**](https://peps.python.org/pep-0768/). This includes both the functionality to schedule code for
      execution in another process and the functionality to receive code for
      execution in the current process.

      This option is only available on some platforms and will do nothing
      if is not supported on the current system. See also
      [`PYTHON_DISABLE_REMOTE_DEBUG`](#envvar-PYTHON_DISABLE_REMOTE_DEBUG) and [**PEP 768**](https://peps.python.org/pep-0768/).

      Added in version 3.14.
    * `-X cpu_count=n` overrides [`os.cpu_count()`](../library/os.html#os.cpu_count "os.cpu_count"),
      [`os.process_cpu_count()`](../library/os.html#os.process_cpu_count "os.process_cpu_count"), and [`multiprocessing.cpu_count()`](../library/multiprocessing.html#multiprocessing.cpu_count "multiprocessing.cpu_count").
      *n* must be greater than or equal to 1.
      This option may be useful for users who need to limit CPU resources of a
      container system. See also [`PYTHON_CPU_COUNT`](#envvar-PYTHON_CPU_COUNT).
      If *n* is `default`, nothing is overridden.

      Added in version 3.13.
    * `-X presite=package.module` specifies a module that should be
      imported before the [`site`](../library/site.html#module-site "site: Module responsible for site-specific configuration.") module is executed and before the
      [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") module exists. Therefore, the imported module isnât
      `__main__`. This can be used to execute code early during Python
      initialization. Python needs to be [built in debug mode](configure.html#debug-build)
      for this option to exist. See also [`PYTHON_PRESITE`](#envvar-PYTHON_PRESITE).

      Added in version 3.13.
    * `-X gil=0,1` forces the GIL to be disabled or enabled,
      respectively. Setting to `0` is only available in builds configured with
      [`--disable-gil`](configure.html#cmdoption-disable-gil). See also [`PYTHON_GIL`](#envvar-PYTHON_GIL) and
      [Free-threaded CPython](../whatsnew/3.13.html#whatsnew313-free-threaded-cpython).

      Added in version 3.13.
    * `-X thread_inherit_context=0,1` causes [`Thread`](../library/threading.html#threading.Thread "threading.Thread")
      to, by default, use a copy of context of the caller of
      `Thread.start()` when starting. Otherwise, threads will start
      with an empty context. If unset, the value of this option defaults
      to `1` on free-threaded builds and to `0` otherwise. See also
      [`PYTHON_THREAD_INHERIT_CONTEXT`](#envvar-PYTHON_THREAD_INHERIT_CONTEXT).

      Added in version 3.14.
    * `-X context_aware_warnings=0,1` causes the
      [`warnings.catch_warnings`](../library/warnings.html#warnings.catch_warnings "warnings.catch_warnings") context manager to use a
      [`ContextVar`](../library/contextvars.html#contextvars.ContextVar "contextvars.ContextVar") to store warnings filter state. If
      unset, the value of this option defaults to `1` on free-threaded builds
      and to `0` otherwise. See also [`PYTHON_CONTEXT_AWARE_WARNINGS`](#envvar-PYTHON_CONTEXT_AWARE_WARNINGS).

      Added in version 3.14.
    * `-X tlbc=0,1` enables (1, the default) or disables (0) thread-local
      bytecode in builds configured with [`--disable-gil`](configure.html#cmdoption-disable-gil). When disabled,
      this also disables the specializing interpreter. See also
      [`PYTHON_TLBC`](#envvar-PYTHON_TLBC).

      Added in version 3.14.

    It also allows passing arbitrary values and retrieving them through the
    [`sys._xoptions`](../library/sys.html#sys._xoptions "sys._xoptions") dictionary.

    Added in version 3.2.

    Changed in version 3.9: Removed the `-X showalloccount` option.

    Changed in version 3.10: Removed the `-X oldparser` option.

Removed in version 3.14: `-J` is no longer reserved for use by [Jython](https://www.jython.org/),
and now has no special meaning.

### 1.1.4. Controlling color[Â¶](#controlling-color "Link to this heading")

The Python interpreter is configured by default to use colors to highlight
output in certain situations such as when displaying tracebacks. This
behavior can be controlled by setting different environment variables.

Setting the environment variable `TERM` to `dumb` will disable color.

If the [`FORCE_COLOR`](https://force-color.org/) environment variable is set, then color will be
enabled regardless of the value of TERM. This is useful on CI systems which
arenât terminals but can still display ANSI escape sequences.

If the [`NO_COLOR`](https://no-color.org/) environment variable is set, Python will disable all color
in the output. This takes precedence over `FORCE_COLOR`.

All these environment variables are used also by other tools to control color
output. To control the color output only in the Python interpreter, the
[`PYTHON_COLORS`](#envvar-PYTHON_COLORS) environment variable can be used. This variable takes
precedence over `NO_COLOR`, which in turn takes precedence over
`FORCE_COLOR`.

## 1.2. Environment variables[Â¶](#environment-variables "Link to this heading")

These environment variables influence Pythonâs behavior, they are processed
before the command-line switches other than -E or -I. It is customary that
command-line switches override environmental variables where there is a
conflict.

PYTHONHOME[Â¶](#envvar-PYTHONHOME "Link to this definition")
:   Change the location of the standard Python libraries. By default, the
    libraries are searched in `prefix/lib/pythonversion` and
    `exec_prefix/lib/pythonversion`, where `prefix` and
    `exec_prefix` are installation-dependent directories, both defaulting
    to `/usr/local`.

    When [`PYTHONHOME`](#envvar-PYTHONHOME) is set to a single directory, its value replaces
    both `prefix` and `exec_prefix`. To specify different values
    for these, set `PYTHONHOME` to `prefix:exec_prefix`.

PYTHONPATH[Â¶](#envvar-PYTHONPATH "Link to this definition")
:   Augment the default search path for module files. The format is the same as
    the shellâs `PATH`: one or more directory pathnames separated by
    [`os.pathsep`](../library/os.html#os.pathsep "os.pathsep") (e.g. colons on Unix or semicolons on Windows).
    Non-existent directories are silently ignored.

    In addition to normal directories, individual [`PYTHONPATH`](#envvar-PYTHONPATH) entries
    may refer to zipfiles containing pure Python modules (in either source or
    compiled form). Extension modules cannot be imported from zipfiles.

    The default search path is installation dependent, but generally begins with
    `prefix/lib/pythonversion` (see [`PYTHONHOME`](#envvar-PYTHONHOME) above). It
    is *always* appended to [`PYTHONPATH`](#envvar-PYTHONPATH).

    An additional directory will be inserted in the search path in front of
    [`PYTHONPATH`](#envvar-PYTHONPATH) as described above under
    [Interface options](#using-on-interface-options). The search path can be manipulated from
    within a Python program as the variable [`sys.path`](../library/sys.html#sys.path "sys.path").

PYTHONSAFEPATH[Â¶](#envvar-PYTHONSAFEPATH "Link to this definition")
:   If this is set to a non-empty string, donât prepend a potentially unsafe
    path to [`sys.path`](../library/sys.html#sys.path "sys.path"): see the [`-P`](#cmdoption-P) option for details.

    Added in version 3.11.

PYTHONPLATLIBDIR[Â¶](#envvar-PYTHONPLATLIBDIR "Link to this definition")
:   If this is set to a non-empty string, it overrides the [`sys.platlibdir`](../library/sys.html#sys.platlibdir "sys.platlibdir")
    value.

    Added in version 3.9.

PYTHONSTARTUP[Â¶](#envvar-PYTHONSTARTUP "Link to this definition")
:   If this is the name of a readable file, the Python commands in that file are
    executed before the first prompt is displayed in interactive mode. The file
    is executed in the same namespace where interactive commands are executed so
    that objects defined or imported in it can be used without qualification in
    the interactive session. You can also change the prompts [`sys.ps1`](../library/sys.html#sys.ps1 "sys.ps1") and
    [`sys.ps2`](../library/sys.html#sys.ps2 "sys.ps2") and the hook [`sys.__interactivehook__`](../library/sys.html#sys.__interactivehook__ "sys.__interactivehook__") in this file.

    Raises an [auditing event](../library/sys.html#auditing) `cpython.run_startup` with
    the filename as the argument when called on startup.

PYTHONOPTIMIZE[Â¶](#envvar-PYTHONOPTIMIZE "Link to this definition")
:   If this is set to a non-empty string it is equivalent to specifying the
    [`-O`](#cmdoption-O) option. If set to an integer, it is equivalent to specifying
    `-O` multiple times.

PYTHONBREAKPOINT[Â¶](#envvar-PYTHONBREAKPOINT "Link to this definition")
:   If this is set, it names a callable using dotted-path notation. The module
    containing the callable will be imported and then the callable will be run
    by the default implementation of [`sys.breakpointhook()`](../library/sys.html#sys.breakpointhook "sys.breakpointhook") which itself is
    called by built-in [`breakpoint()`](../library/functions.html#breakpoint "breakpoint"). If not set, or set to the empty
    string, it is equivalent to the value âpdb.set\_traceâ. Setting this to the
    string â0â causes the default implementation of `sys.breakpointhook()`
    to do nothing but return immediately.

    Added in version 3.7.

PYTHONDEBUG[Â¶](#envvar-PYTHONDEBUG "Link to this definition")
:   If this is set to a non-empty string it is equivalent to specifying the
    [`-d`](#cmdoption-d) option. If set to an integer, it is equivalent to specifying
    `-d` multiple times.

    This environment variable requires a [debug build of Python](configure.html#debug-build), otherwise itâs ignored.

PYTHONINSPECT[Â¶](#envvar-PYTHONINSPECT "Link to this definition")
:   If this is set to a non-empty string it is equivalent to specifying the
    [`-i`](#cmdoption-i) option.

    This variable can also be modified by Python code using [`os.environ`](../library/os.html#os.environ "os.environ")
    to force inspect mode on program termination.

    Raises an [auditing event](../library/sys.html#auditing) `cpython.run_stdin` with no arguments.

    Changed in version 3.12.5: (also 3.11.10, 3.10.15, 3.9.20, and 3.8.20)
    Emits audit events.

    Changed in version 3.13: Uses PyREPL if possible, in which case [`PYTHONSTARTUP`](#envvar-PYTHONSTARTUP) is
    also executed. Emits audit events.

PYTHONUNBUFFERED[Â¶](#envvar-PYTHONUNBUFFERED "Link to this definition")
:   If this is set to a non-empty string it is equivalent to specifying the
    [`-u`](#cmdoption-u) option.

PYTHONVERBOSE[Â¶](#envvar-PYTHONVERBOSE "Link to this definition")
:   If this is set to a non-empty string it is equivalent to specifying the
    [`-v`](#cmdoption-v) option. If set to an integer, it is equivalent to specifying
    `-v` multiple times.

PYTHONCASEOK[Â¶](#envvar-PYTHONCASEOK "Link to this definition")
:   If this is set, Python ignores case in [`import`](../reference/simple_stmts.html#import) statements. This
    only works on Windows and macOS.

PYTHONDONTWRITEBYTECODE[Â¶](#envvar-PYTHONDONTWRITEBYTECODE "Link to this definition")
:   If this is set to a non-empty string, Python wonât try to write `.pyc`
    files on the import of source modules. This is equivalent to
    specifying the [`-B`](#cmdoption-B) option.

PYTHONPYCACHEPREFIX[Â¶](#envvar-PYTHONPYCACHEPREFIX "Link to this definition")
:   If this is set, Python will write `.pyc` files in a mirror directory tree
    at this path, instead of in `__pycache__` directories within the source
    tree. This is equivalent to specifying the [`-X`](#cmdoption-X)
    `pycache_prefix=PATH` option.

    Added in version 3.8.

PYTHONHASHSEED[Â¶](#envvar-PYTHONHASHSEED "Link to this definition")
:   If this variable is not set or set to `random`, a random value is used
    to seed the hashes of str and bytes objects.

    If [`PYTHONHASHSEED`](#envvar-PYTHONHASHSEED) is set to an integer value, it is used as a fixed
    seed for generating the hash() of the types covered by the hash
    randomization.

    Its purpose is to allow repeatable hashing, such as for selftests for the
    interpreter itself, or to allow a cluster of python processes to share hash
    values.

    The integer must be a decimal number in the range [0,4294967295]. Specifying
    the value 0 will disable hash randomization.

    Added in version 3.2.3.

PYTHONINTMAXSTRDIGITS[Â¶](#envvar-PYTHONINTMAXSTRDIGITS "Link to this definition")
:   If this variable is set to an integer, it is used to configure the
    interpreterâs global [integer string conversion length limitation](../library/stdtypes.html#int-max-str-digits).

    Added in version 3.11.

PYTHONIOENCODING[Â¶](#envvar-PYTHONIOENCODING "Link to this definition")
:   If this is set before running the interpreter, it overrides the encoding used
    for stdin/stdout/stderr, in the syntax `encodingname:errorhandler`. Both
    the `encodingname` and the `:errorhandler` parts are optional and have
    the same meaning as in [`str.encode()`](../library/stdtypes.html#str.encode "str.encode").

    For stderr, the `:errorhandler` part is ignored; the handler will always be
    `'backslashreplace'`.

    Changed in version 3.4: The `encodingname` part is now optional.

    Changed in version 3.6: On Windows, the encoding specified by this variable is ignored for interactive
    console buffers unless [`PYTHONLEGACYWINDOWSSTDIO`](#envvar-PYTHONLEGACYWINDOWSSTDIO) is also specified.
    Files and pipes redirected through the standard streams are not affected.

PYTHONNOUSERSITE[Â¶](#envvar-PYTHONNOUSERSITE "Link to this definition")
:   If this is set, Python wonât add the [`user site-packages directory`](../library/site.html#site.USER_SITE "site.USER_SITE") to [`sys.path`](../library/sys.html#sys.path "sys.path").

    See also

    [**PEP 370**](https://peps.python.org/pep-0370/) â Per user site-packages directory

PYTHONUSERBASE[Â¶](#envvar-PYTHONUSERBASE "Link to this definition")
:   Defines the [`user base directory`](../library/site.html#site.USER_BASE "site.USER_BASE"), which is used to
    compute the path of the [`user site-packages directory`](../library/site.html#site.USER_SITE "site.USER_SITE")
    and [installation paths](../library/sysconfig.html#sysconfig-user-scheme) for
    `python -m pip install --user`.

    See also

    [**PEP 370**](https://peps.python.org/pep-0370/) â Per user site-packages directory

PYTHONEXECUTABLE[Â¶](#envvar-PYTHONEXECUTABLE "Link to this definition")
:   If this environment variable is set, `sys.argv[0]` will be set to its
    value instead of the value got through the C runtime. Only works on
    macOS.

PYTHONWARNINGS[Â¶](#envvar-PYTHONWARNINGS "Link to this definition")
:   This is equivalent to the [`-W`](#cmdoption-W) option. If set to a comma
    separated string, it is equivalent to specifying `-W` multiple
    times, with filters later in the list taking precedence over those earlier
    in the list.

    The simplest settings apply a particular action unconditionally to all
    warnings emitted by a process (even those that are otherwise ignored by
    default):

    ```
    PYTHONWARNINGS=default  # Warn once per call location
    PYTHONWARNINGS=error    # Convert to exceptions
    PYTHONWARNINGS=always   # Warn every time
    PYTHONWARNINGS=all      # Same as PYTHONWARNINGS=always
    PYTHONWARNINGS=module   # Warn once per calling module
    PYTHONWARNINGS=once     # Warn once per Python process
    PYTHONWARNINGS=ignore   # Never warn
    ```

    See [The Warnings Filter](../library/warnings.html#warning-filter) and [Describing Warning Filters](../library/warnings.html#describing-warning-filters) for more
    details.

PYTHONFAULTHANDLER[Â¶](#envvar-PYTHONFAULTHANDLER "Link to this definition")
:   If this environment variable is set to a non-empty string,
    [`faulthandler.enable()`](../library/faulthandler.html#faulthandler.enable "faulthandler.enable") is called at startup: install a handler for
    [`SIGSEGV`](../library/signal.html#signal.SIGSEGV "signal.SIGSEGV"), [`SIGFPE`](../library/signal.html#signal.SIGFPE "signal.SIGFPE"),
    [`SIGABRT`](../library/signal.html#signal.SIGABRT "signal.SIGABRT"), [`SIGBUS`](../library/signal.html#signal.SIGBUS "signal.SIGBUS") and
    [`SIGILL`](../library/signal.html#signal.SIGILL "signal.SIGILL") signals to dump the Python traceback.
    This is equivalent to [`-X`](#cmdoption-X) `faulthandler` option.

    Added in version 3.3.

PYTHONTRACEMALLOC[Â¶](#envvar-PYTHONTRACEMALLOC "Link to this definition")
:   If this environment variable is set to a non-empty string, start tracing
    Python memory allocations using the [`tracemalloc`](../library/tracemalloc.html#module-tracemalloc "tracemalloc: Trace memory allocations.") module. The value of
    the variable is the maximum number of frames stored in a traceback of a
    trace. For example, `PYTHONTRACEMALLOC=1` stores only the most recent
    frame.
    See the [`tracemalloc.start()`](../library/tracemalloc.html#tracemalloc.start "tracemalloc.start") function for more information.
    This is equivalent to setting the [`-X`](#cmdoption-X) `tracemalloc` option.

    Added in version 3.4.

PYTHONPROFILEIMPORTTIME[Â¶](#envvar-PYTHONPROFILEIMPORTTIME "Link to this definition")
:   If this environment variable is set to `1`, Python will show
    how long each import takes. If set to `2`, Python will include output for
    imported modules that have already been loaded.
    This is equivalent to setting the [`-X`](#cmdoption-X) `importtime` option.

    Added in version 3.7.

    Changed in version 3.14: Added `PYTHONPROFILEIMPORTTIME=2` to also trace imports of loaded modules.

PYTHONASYNCIODEBUG[Â¶](#envvar-PYTHONASYNCIODEBUG "Link to this definition")
:   If this environment variable is set to a non-empty string, enable the
    [debug mode](../library/asyncio-dev.html#asyncio-debug-mode) of the [`asyncio`](../library/asyncio.html#module-asyncio "asyncio: Asynchronous I/O.") module.

    Added in version 3.4.

PYTHONMALLOC[Â¶](#envvar-PYTHONMALLOC "Link to this definition")
:   Set the Python memory allocators and/or install debug hooks.

    Set the family of memory allocators used by Python:

    * `default`: use the [default memory allocators](../c-api/memory.html#default-memory-allocators).
    * `malloc`: use the `malloc()` function of the C library
      for all domains ([`PYMEM_DOMAIN_RAW`](../c-api/memory.html#c.PYMEM_DOMAIN_RAW "PYMEM_DOMAIN_RAW"), [`PYMEM_DOMAIN_MEM`](../c-api/memory.html#c.PYMEM_DOMAIN_MEM "PYMEM_DOMAIN_MEM"),
      [`PYMEM_DOMAIN_OBJ`](../c-api/memory.html#c.PYMEM_DOMAIN_OBJ "PYMEM_DOMAIN_OBJ")).
    * `pymalloc`: use the [pymalloc allocator](../c-api/memory.html#pymalloc) for
      [`PYMEM_DOMAIN_MEM`](../c-api/memory.html#c.PYMEM_DOMAIN_MEM "PYMEM_DOMAIN_MEM") and [`PYMEM_DOMAIN_OBJ`](../c-api/memory.html#c.PYMEM_DOMAIN_OBJ "PYMEM_DOMAIN_OBJ") domains and use
      the `malloc()` function for the [`PYMEM_DOMAIN_RAW`](../c-api/memory.html#c.PYMEM_DOMAIN_RAW "PYMEM_DOMAIN_RAW") domain.
    * `mimalloc`: use the [mimalloc allocator](../c-api/memory.html#mimalloc) for
      [`PYMEM_DOMAIN_MEM`](../c-api/memory.html#c.PYMEM_DOMAIN_MEM "PYMEM_DOMAIN_MEM") and [`PYMEM_DOMAIN_OBJ`](../c-api/memory.html#c.PYMEM_DOMAIN_OBJ "PYMEM_DOMAIN_OBJ") domains and use
      the `malloc()` function for the [`PYMEM_DOMAIN_RAW`](../c-api/memory.html#c.PYMEM_DOMAIN_RAW "PYMEM_DOMAIN_RAW") domain.

    Install [debug hooks](../c-api/memory.html#pymem-debug-hooks):

    * `debug`: install debug hooks on top of the [default memory
      allocators](../c-api/memory.html#default-memory-allocators).
    * `malloc_debug`: same as `malloc` but also install debug hooks.
    * `pymalloc_debug`: same as `pymalloc` but also install debug hooks.
    * `mimalloc_debug`: same as `mimalloc` but also install debug hooks.

    Note

    In the [free-threaded](../glossary.html#term-free-threading) build, the `malloc`,
    `malloc_debug`, `pymalloc`, and `pymalloc_debug` values are not
    supported. Only `default`, `debug`, `mimalloc`, and
    `mimalloc_debug` are accepted.

    Added in version 3.6.

    Changed in version 3.7: Added the `"default"` allocator.

PYTHONMALLOCSTATS[Â¶](#envvar-PYTHONMALLOCSTATS "Link to this definition")
:   If set to a non-empty string, Python will print statistics of the
    [pymalloc memory allocator](../c-api/memory.html#pymalloc) or the
    [mimalloc memory allocator](../c-api/memory.html#mimalloc) (whichever is in use)
    every time a new object arena is created, and on shutdown.

    This variable is ignored if the [`PYTHONMALLOC`](#envvar-PYTHONMALLOC) environment variable
    is used to force the `malloc()` allocator of the C library, or if
    Python is configured without both `pymalloc` and `mimalloc` support.

    Changed in version 3.6: This variable can now also be used on Python compiled in release mode.
    It now has no effect if set to an empty string.

PYTHONLEGACYWINDOWSFSENCODING[Â¶](#envvar-PYTHONLEGACYWINDOWSFSENCODING "Link to this definition")
:   If set to a non-empty string, the default [filesystem encoding and
    error handler](../glossary.html#term-filesystem-encoding-and-error-handler) mode will revert to their pre-3.6 values of âmbcsâ and
    âreplaceâ, respectively. Otherwise, the new defaults âutf-8â and
    âsurrogatepassâ are used.

    This may also be enabled at runtime with
    [`sys._enablelegacywindowsfsencoding()`](../library/sys.html#sys._enablelegacywindowsfsencoding "sys._enablelegacywindowsfsencoding").

    [Availability](../library/intro.html#availability): Windows.

    Added in version 3.6: See [**PEP 529**](https://peps.python.org/pep-0529/) for more details.

PYTHONLEGACYWINDOWSSTDIO[Â¶](#envvar-PYTHONLEGACYWINDOWSSTDIO "Link to this definition")
:   If set to a non-empty string, does not use the new console reader and
    writer. This means that Unicode characters will be encoded according to
    the active console code page, rather than using utf-8.

    This variable is ignored if the standard streams are redirected (to files
    or pipes) rather than referring to console buffers.

    [Availability](../library/intro.html#availability): Windows.

    Added in version 3.6.

PYTHONCOERCECLOCALE[Â¶](#envvar-PYTHONCOERCECLOCALE "Link to this definition")
:   If set to the value `0`, causes the main Python command line application
    to skip coercing the legacy ASCII-based C and POSIX locales to a more
    capable UTF-8 based alternative.

    If this variable is *not* set (or is set to a value other than `0`), the
    `LC_ALL` locale override environment variable is also not set, and the
    current locale reported for the `LC_CTYPE` category is either the default
    `C` locale, or else the explicitly ASCII-based `POSIX` locale, then the
    Python CLI will attempt to configure the following locales for the
    `LC_CTYPE` category in the order listed before loading the interpreter
    runtime:

    * `C.UTF-8`
    * `C.utf8`
    * `UTF-8`

    If setting one of these locale categories succeeds, then the `LC_CTYPE`
    environment variable will also be set accordingly in the current process
    environment before the Python runtime is initialized. This ensures that in
    addition to being seen by both the interpreter itself and other locale-aware
    components running in the same process (such as the GNU `readline`
    library), the updated setting is also seen in subprocesses (regardless of
    whether or not those processes are running a Python interpreter), as well as
    in operations that query the environment rather than the current C locale
    (such as Pythonâs own [`locale.getdefaultlocale()`](../library/locale.html#locale.getdefaultlocale "locale.getdefaultlocale")).

    Configuring one of these locales (either explicitly or via the above
    implicit locale coercion) automatically enables the `surrogateescape`
    [error handler](../library/codecs.html#error-handlers) for [`sys.stdin`](../library/sys.html#sys.stdin "sys.stdin") and
    [`sys.stdout`](../library/sys.html#sys.stdout "sys.stdout") ([`sys.stderr`](../library/sys.html#sys.stderr "sys.stderr") continues to use `backslashreplace`
    as it does in any other locale). This stream handling behavior can be
    overridden using [`PYTHONIOENCODING`](#envvar-PYTHONIOENCODING) as usual.

    For debugging purposes, setting `PYTHONCOERCECLOCALE=warn` will cause
    Python to emit warning messages on `stderr` if either the locale coercion
    activates, or else if a locale that *would* have triggered coercion is
    still active when the Python runtime is initialized.

    Also note that even when locale coercion is disabled, or when it fails to
    find a suitable target locale, [`PYTHONUTF8`](#envvar-PYTHONUTF8) will still activate by
    default in legacy ASCII-based locales. Both features must be disabled in
    order to force the interpreter to use `ASCII` instead of `UTF-8` for
    system interfaces.

    [Availability](../library/intro.html#availability): Unix.

    Added in version 3.7: See [**PEP 538**](https://peps.python.org/pep-0538/) for more details.

PYTHONDEVMODE[Â¶](#envvar-PYTHONDEVMODE "Link to this definition")
:   If this environment variable is set to a non-empty string, enable
    [Python Development Mode](../library/devmode.html#devmode), introducing additional runtime
    checks that are too expensive to be enabled by default.
    This is equivalent to setting the [`-X`](#cmdoption-X) `dev` option.

    Added in version 3.7.

PYTHONUTF8[Â¶](#envvar-PYTHONUTF8 "Link to this definition")
:   If set to `1`, enable the [Python UTF-8 Mode](../library/os.html#utf8-mode).

    If set to `0`, disable the [Python UTF-8 Mode](../library/os.html#utf8-mode).

    Setting any other non-empty string causes an error during interpreter
    initialisation.

    Added in version 3.7.

PYTHONWARNDEFAULTENCODING[Â¶](#envvar-PYTHONWARNDEFAULTENCODING "Link to this definition")
:   If this environment variable is set to a non-empty string, issue a
    [`EncodingWarning`](../library/exceptions.html#EncodingWarning "EncodingWarning") when the locale-specific default encoding is used.

    See [Opt-in EncodingWarning](../library/io.html#io-encoding-warning) for details.

    Added in version 3.10.

PYTHONNODEBUGRANGES[Â¶](#envvar-PYTHONNODEBUGRANGES "Link to this definition")
:   If this variable is set, it disables the inclusion of the tables mapping
    extra location information (end line, start column offset and end column
    offset) to every instruction in code objects. This is useful when smaller
    code objects and pyc files are desired as well as suppressing the extra visual
    location indicators when the interpreter displays tracebacks.

    Added in version 3.11.

PYTHONPERFSUPPORT[Â¶](#envvar-PYTHONPERFSUPPORT "Link to this definition")
:   If this variable is set to a nonzero value, it enables support for
    the Linux `perf` profiler so Python calls can be detected by it.

    If set to `0`, disable Linux `perf` profiler support.

    See also the [`-X perf`](#cmdoption-X) command-line option
    and [Python support for the Linux perf profiler](../howto/perf_profiling.html#perf-profiling).

    Added in version 3.12.

PYTHON\_PERF\_JIT\_SUPPORT[Â¶](#envvar-PYTHON_PERF_JIT_SUPPORT "Link to this definition")
:   If this variable is set to a nonzero value, it enables support for
    the Linux `perf` profiler so Python calls can be detected by it
    using DWARF information.

    If set to `0`, disable Linux `perf` profiler support.

    See also the [`-X perf_jit`](#cmdoption-X) command-line option
    and [Python support for the Linux perf profiler](../howto/perf_profiling.html#perf-profiling).

    Added in version 3.13.

PYTHON\_DISABLE\_REMOTE\_DEBUG[Â¶](#envvar-PYTHON_DISABLE_REMOTE_DEBUG "Link to this definition")
:   If this variable is set to a non-empty string, it disables the remote
    debugging feature described in [**PEP 768**](https://peps.python.org/pep-0768/). This includes both the functionality
    to schedule code for execution in another process and the functionality to
    receive code for execution in the current process.

    See also the [`-X disable_remote_debug`](#cmdoption-X) command-line option.

    Added in version 3.14.

PYTHON\_CPU\_COUNT[Â¶](#envvar-PYTHON_CPU_COUNT "Link to this definition")
:   If this variable is set to a positive integer, it overrides the return
    values of [`os.cpu_count()`](../library/os.html#os.cpu_count "os.cpu_count") and [`os.process_cpu_count()`](../library/os.html#os.process_cpu_count "os.process_cpu_count").

    See also the [`-X cpu_count`](#cmdoption-X) command-line option.

    Added in version 3.13.

PYTHON\_FROZEN\_MODULES[Â¶](#envvar-PYTHON_FROZEN_MODULES "Link to this definition")
:   If this variable is set to `on` or `off`, it determines whether or not
    frozen modules are ignored by the import machinery. A value of `on` means
    they get imported and `off` means they are ignored. The default is `on`
    for non-debug builds (the normal case) and `off` for debug builds.
    Note that the `importlib_bootstrap` and
    `importlib_bootstrap_external` frozen modules are always used, even
    if this flag is set to `off`.

    See also the [`-X frozen_modules`](#cmdoption-X) command-line option.

    Added in version 3.13.

PYTHON\_COLORS[Â¶](#envvar-PYTHON_COLORS "Link to this definition")
:   If this variable is set to `1`, the interpreter will colorize various kinds
    of output. Setting it to `0` deactivates this behavior.
    See also [Controlling color](#using-on-controlling-color).

    Added in version 3.13.

PYTHON\_BASIC\_REPL[Â¶](#envvar-PYTHON_BASIC_REPL "Link to this definition")
:   If this variable is set to any value, the interpreter will not attempt to
    load the Python-based [REPL](../glossary.html#term-REPL) that requires [`readline`](../library/readline.html#module-readline "readline: GNU readline support for Python."), and will
    instead use the traditional parser-based REPL.

    Added in version 3.13.

PYTHON\_HISTORY[Â¶](#envvar-PYTHON_HISTORY "Link to this definition")
:   This environment variable can be used to set the location of a
    `.python_history` file (by default, it is `.python_history` in the
    userâs home directory).

    Added in version 3.13.

PYTHON\_GIL[Â¶](#envvar-PYTHON_GIL "Link to this definition")
:   If this variable is set to `1`, the global interpreter lock (GIL) will be
    forced on. Setting it to `0` forces the GIL off (needs Python configured with
    the [`--disable-gil`](configure.html#cmdoption-disable-gil) build option).

    See also the [`-X gil`](#cmdoption-X) command-line option, which takes
    precedence over this variable, and [Free-threaded CPython](../whatsnew/3.13.html#whatsnew313-free-threaded-cpython).

    Added in version 3.13.

PYTHON\_THREAD\_INHERIT\_CONTEXT[Â¶](#envvar-PYTHON_THREAD_INHERIT_CONTEXT "Link to this definition")
:   If this variable is set to `1` then [`Thread`](../library/threading.html#threading.Thread "threading.Thread") will,
    by default, use a copy of context of the caller of `Thread.start()`
    when starting. Otherwise, new threads will start with an empty context.
    If unset, this variable defaults to `1` on free-threaded builds and to
    `0` otherwise. See also [`-X thread_inherit_context`](#cmdoption-X).

    Added in version 3.14.

PYTHON\_CONTEXT\_AWARE\_WARNINGS[Â¶](#envvar-PYTHON_CONTEXT_AWARE_WARNINGS "Link to this definition")
:   If set to `1` then the [`warnings.catch_warnings`](../library/warnings.html#warnings.catch_warnings "warnings.catch_warnings") context
    manager will use a [`ContextVar`](../library/contextvars.html#contextvars.ContextVar "contextvars.ContextVar") to store warnings
    filter state. If unset, this variable defaults to `1` on
    free-threaded builds and to `0` otherwise. See [`-X
    context_aware_warnings`](#cmdoption-X).

    Added in version 3.14.

PYTHON\_JIT[Â¶](#envvar-PYTHON_JIT "Link to this definition")
:   On builds where experimental just-in-time compilation is available, this
    variable can force the JIT to be disabled (`0`) or enabled (`1`) at
    interpreter startup.

    Added in version 3.13.

PYTHON\_TLBC[Â¶](#envvar-PYTHON_TLBC "Link to this definition")
:   If set to `1` enables thread-local bytecode. If set to `0` thread-local
    bytecode and the specializing interpreter are disabled. Only applies to
    builds configured with [`--disable-gil`](configure.html#cmdoption-disable-gil).

    See also the [`-X tlbc`](#cmdoption-X) command-line option.

    Added in version 3.14.

### 1.2.1. Debug-mode variables[Â¶](#debug-mode-variables "Link to this heading")

PYTHONDUMPREFS[Â¶](#envvar-PYTHONDUMPREFS "Link to this definition")
:   If set, Python will dump objects and reference counts still alive after
    shutting down the interpreter.

    Needs Python configured with the [`--with-trace-refs`](configure.html#cmdoption-with-trace-refs) build option.

PYTHONDUMPREFSFILE[Â¶](#envvar-PYTHONDUMPREFSFILE "Link to this definition")
:   If set, Python will dump objects and reference counts still alive
    after shutting down the interpreter into a file under the path given
    as the value to this environment variable.

    Needs Python configured with the [`--with-trace-refs`](configure.html#cmdoption-with-trace-refs) build option.

    Added in version 3.11.

PYTHON\_PRESITE[Â¶](#envvar-PYTHON_PRESITE "Link to this definition")
:   If this variable is set to a module, that module will be imported
    early in the interpreter lifecycle, before the [`site`](../library/site.html#module-site "site: Module responsible for site-specific configuration.") module is
    executed, and before the [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") module is created.
    Therefore, the imported module is not treated as `__main__`.

    This can be used to execute code early during Python initialization.

    To import a submodule, use `package.module` as the value, like in
    an import statement.

    See also the [`-X presite`](#cmdoption-X) command-line option,
    which takes precedence over this variable.

    Needs Python configured with the [`--with-pydebug`](configure.html#cmdoption-with-pydebug) build option.

    Added in version 3.13.