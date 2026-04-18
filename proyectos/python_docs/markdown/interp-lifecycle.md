# Interpreter initialization and finalization[Â¶](#interpreter-initialization-and-finalization "Link to this heading")

See [Python Initialization Configuration](init_config.html#init-config) for details
on how to configure the interpreter prior to initialization.

## Before Python initialization[Â¶](#before-python-initialization "Link to this heading")

In an application embedding Python, the [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize") function must
be called before using any other Python/C API functions; with the exception of
a few functions and the [global configuration variables](#global-conf-vars).

The following functions can be safely called before Python is initialized:

* Functions that initialize the interpreter:

  + [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize")
  + [`Py_InitializeEx()`](#c.Py_InitializeEx "Py_InitializeEx")
  + [`Py_InitializeFromConfig()`](#c.Py_InitializeFromConfig "Py_InitializeFromConfig")
  + [`Py_BytesMain()`](#c.Py_BytesMain "Py_BytesMain")
  + [`Py_Main()`](#c.Py_Main "Py_Main")
  + the runtime pre-initialization functions covered in [Python Initialization Configuration](init_config.html#init-config)
* Configuration functions:

  + [`PyImport_AppendInittab()`](import.html#c.PyImport_AppendInittab "PyImport_AppendInittab")
  + [`PyImport_ExtendInittab()`](import.html#c.PyImport_ExtendInittab "PyImport_ExtendInittab")
  + `PyInitFrozenExtensions()`
  + [`PyMem_SetAllocator()`](memory.html#c.PyMem_SetAllocator "PyMem_SetAllocator")
  + [`PyMem_SetupDebugHooks()`](memory.html#c.PyMem_SetupDebugHooks "PyMem_SetupDebugHooks")
  + [`PyObject_SetArenaAllocator()`](memory.html#c.PyObject_SetArenaAllocator "PyObject_SetArenaAllocator")
  + [`Py_SetProgramName()`](#c.Py_SetProgramName "Py_SetProgramName")
  + [`Py_SetPythonHome()`](#c.Py_SetPythonHome "Py_SetPythonHome")
  + the configuration functions covered in [Python Initialization Configuration](init_config.html#init-config)
* Informative functions:

  + [`Py_IsInitialized()`](#c.Py_IsInitialized "Py_IsInitialized")
  + [`PyMem_GetAllocator()`](memory.html#c.PyMem_GetAllocator "PyMem_GetAllocator")
  + [`PyObject_GetArenaAllocator()`](memory.html#c.PyObject_GetArenaAllocator "PyObject_GetArenaAllocator")
  + [`Py_GetBuildInfo()`](#c.Py_GetBuildInfo "Py_GetBuildInfo")
  + [`Py_GetCompiler()`](#c.Py_GetCompiler "Py_GetCompiler")
  + [`Py_GetCopyright()`](#c.Py_GetCopyright "Py_GetCopyright")
  + [`Py_GetPlatform()`](#c.Py_GetPlatform "Py_GetPlatform")
  + [`Py_GetVersion()`](#c.Py_GetVersion "Py_GetVersion")
  + [`Py_IsInitialized()`](#c.Py_IsInitialized "Py_IsInitialized")
* Utilities:

  + [`Py_DecodeLocale()`](sys.html#c.Py_DecodeLocale "Py_DecodeLocale")
  + the status reporting and utility functions covered in [Python Initialization Configuration](init_config.html#init-config)
* Memory allocators:

  + [`PyMem_RawMalloc()`](memory.html#c.PyMem_RawMalloc "PyMem_RawMalloc")
  + [`PyMem_RawRealloc()`](memory.html#c.PyMem_RawRealloc "PyMem_RawRealloc")
  + [`PyMem_RawCalloc()`](memory.html#c.PyMem_RawCalloc "PyMem_RawCalloc")
  + [`PyMem_RawFree()`](memory.html#c.PyMem_RawFree "PyMem_RawFree")
* Synchronization:

  + [`PyMutex_Lock()`](synchronization.html#c.PyMutex_Lock "PyMutex_Lock")
  + [`PyMutex_Unlock()`](synchronization.html#c.PyMutex_Unlock "PyMutex_Unlock")

Note

Despite their apparent similarity to some of the functions listed above,
the following functions **should not be called** before the interpreter has
been initialized: [`Py_EncodeLocale()`](sys.html#c.Py_EncodeLocale "Py_EncodeLocale"), [`PyEval_InitThreads()`](threads.html#c.PyEval_InitThreads "PyEval_InitThreads"), and
[`Py_RunMain()`](#c.Py_RunMain "Py_RunMain").

## Global configuration variables[Â¶](#global-configuration-variables "Link to this heading")

Python has variables for the global configuration to control different features
and options. By default, these flags are controlled by [command line
options](../using/cmdline.html#using-on-interface-options).

When a flag is set by an option, the value of the flag is the number of times
that the option was set. For example, `-b` sets [`Py_BytesWarningFlag`](#c.Py_BytesWarningFlag "Py_BytesWarningFlag")
to 1 and `-bb` sets `Py_BytesWarningFlag` to 2.

int Py\_BytesWarningFlag[Â¶](#c.Py_BytesWarningFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.bytes_warning`](init_config.html#c.PyConfig.bytes_warning "PyConfig.bytes_warning") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Issue a warning when comparing [`bytes`](../library/stdtypes.html#bytes "bytes") or [`bytearray`](../library/stdtypes.html#bytearray "bytearray") with
    [`str`](../library/stdtypes.html#str "str") or `bytes` with [`int`](../library/functions.html#int "int"). Issue an error if greater
    or equal to `2`.

    Set by the [`-b`](../using/cmdline.html#cmdoption-b) option.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_DebugFlag[Â¶](#c.Py_DebugFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.parser_debug`](init_config.html#c.PyConfig.parser_debug "PyConfig.parser_debug") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Turn on parser debugging output (for expert only, depending on compilation
    options).

    Set by the [`-d`](../using/cmdline.html#cmdoption-d) option and the [`PYTHONDEBUG`](../using/cmdline.html#envvar-PYTHONDEBUG) environment
    variable.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_DontWriteBytecodeFlag[Â¶](#c.Py_DontWriteBytecodeFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.write_bytecode`](init_config.html#c.PyConfig.write_bytecode "PyConfig.write_bytecode") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    If set to non-zero, Python wonât try to write `.pyc` files on the
    import of source modules.

    Set by the [`-B`](../using/cmdline.html#cmdoption-B) option and the [`PYTHONDONTWRITEBYTECODE`](../using/cmdline.html#envvar-PYTHONDONTWRITEBYTECODE)
    environment variable.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_FrozenFlag[Â¶](#c.Py_FrozenFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.pathconfig_warnings`](init_config.html#c.PyConfig.pathconfig_warnings "PyConfig.pathconfig_warnings") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Private flag used by `_freeze_module` and `frozenmain` programs.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_HashRandomizationFlag[Â¶](#c.Py_HashRandomizationFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.hash_seed`](init_config.html#c.PyConfig.hash_seed "PyConfig.hash_seed") and [`PyConfig.use_hash_seed`](init_config.html#c.PyConfig.use_hash_seed "PyConfig.use_hash_seed") should
    be used instead, see [Python Initialization Configuration](init_config.html#init-config).

    Set to `1` if the [`PYTHONHASHSEED`](../using/cmdline.html#envvar-PYTHONHASHSEED) environment variable is set to
    a non-empty string.

    If the flag is non-zero, read the [`PYTHONHASHSEED`](../using/cmdline.html#envvar-PYTHONHASHSEED) environment
    variable to initialize the secret hash seed.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_IgnoreEnvironmentFlag[Â¶](#c.Py_IgnoreEnvironmentFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.use_environment`](init_config.html#c.PyConfig.use_environment "PyConfig.use_environment") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Ignore all `PYTHON*` environment variables, e.g.
    [`PYTHONPATH`](../using/cmdline.html#envvar-PYTHONPATH) and [`PYTHONHOME`](../using/cmdline.html#envvar-PYTHONHOME), that might be set.

    Set by the [`-E`](../using/cmdline.html#cmdoption-E) and [`-I`](../using/cmdline.html#cmdoption-I) options.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_InspectFlag[Â¶](#c.Py_InspectFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.inspect`](init_config.html#c.PyConfig.inspect "PyConfig.inspect") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    When a script is passed as first argument or the [`-c`](../using/cmdline.html#cmdoption-c) option is used,
    enter interactive mode after executing the script or the command, even when
    [`sys.stdin`](../library/sys.html#sys.stdin "sys.stdin") does not appear to be a terminal.

    Set by the [`-i`](../using/cmdline.html#cmdoption-i) option and the [`PYTHONINSPECT`](../using/cmdline.html#envvar-PYTHONINSPECT) environment
    variable.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_InteractiveFlag[Â¶](#c.Py_InteractiveFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.interactive`](init_config.html#c.PyConfig.interactive "PyConfig.interactive") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Set by the [`-i`](../using/cmdline.html#cmdoption-i) option.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_IsolatedFlag[Â¶](#c.Py_IsolatedFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.isolated`](init_config.html#c.PyConfig.isolated "PyConfig.isolated") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Run Python in isolated mode. In isolated mode [`sys.path`](../library/sys.html#sys.path "sys.path") contains
    neither the scriptâs directory nor the userâs site-packages directory.

    Set by the [`-I`](../using/cmdline.html#cmdoption-I) option.

    Added in version 3.4.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_LegacyWindowsFSEncodingFlag[Â¶](#c.Py_LegacyWindowsFSEncodingFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyPreConfig.legacy_windows_fs_encoding`](init_config.html#c.PyPreConfig.legacy_windows_fs_encoding "PyPreConfig.legacy_windows_fs_encoding") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    If the flag is non-zero, use the `mbcs` encoding with `replace` error
    handler, instead of the UTF-8 encoding with `surrogatepass` error handler,
    for the [filesystem encoding and error handler](../glossary.html#term-filesystem-encoding-and-error-handler).

    Set to `1` if the [`PYTHONLEGACYWINDOWSFSENCODING`](../using/cmdline.html#envvar-PYTHONLEGACYWINDOWSFSENCODING) environment
    variable is set to a non-empty string.

    See [**PEP 529**](https://peps.python.org/pep-0529/) for more details.

    [Availability](../library/intro.html#availability): Windows.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_LegacyWindowsStdioFlag[Â¶](#c.Py_LegacyWindowsStdioFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.legacy_windows_stdio`](init_config.html#c.PyConfig.legacy_windows_stdio "PyConfig.legacy_windows_stdio") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    If the flag is non-zero, use [`io.FileIO`](../library/io.html#io.FileIO "io.FileIO") instead of
    `io._WindowsConsoleIO` for [`sys`](../library/sys.html#module-sys "sys: Access system-specific parameters and functions.") standard streams.

    Set to `1` if the [`PYTHONLEGACYWINDOWSSTDIO`](../using/cmdline.html#envvar-PYTHONLEGACYWINDOWSSTDIO) environment
    variable is set to a non-empty string.

    See [**PEP 528**](https://peps.python.org/pep-0528/) for more details.

    [Availability](../library/intro.html#availability): Windows.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_NoSiteFlag[Â¶](#c.Py_NoSiteFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.site_import`](init_config.html#c.PyConfig.site_import "PyConfig.site_import") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Disable the import of the module [`site`](../library/site.html#module-site "site: Module responsible for site-specific configuration.") and the site-dependent
    manipulations of [`sys.path`](../library/sys.html#sys.path "sys.path") that it entails. Also disable these
    manipulations if `site` is explicitly imported later (call
    [`site.main()`](../library/site.html#site.main "site.main") if you want them to be triggered).

    Set by the [`-S`](../using/cmdline.html#cmdoption-S) option.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_NoUserSiteDirectory[Â¶](#c.Py_NoUserSiteDirectory "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.user_site_directory`](init_config.html#c.PyConfig.user_site_directory "PyConfig.user_site_directory") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Donât add the [`user site-packages directory`](../library/site.html#site.USER_SITE "site.USER_SITE") to
    [`sys.path`](../library/sys.html#sys.path "sys.path").

    Set by the [`-s`](../using/cmdline.html#cmdoption-s) and [`-I`](../using/cmdline.html#cmdoption-I) options, and the
    [`PYTHONNOUSERSITE`](../using/cmdline.html#envvar-PYTHONNOUSERSITE) environment variable.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_OptimizeFlag[Â¶](#c.Py_OptimizeFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.optimization_level`](init_config.html#c.PyConfig.optimization_level "PyConfig.optimization_level") should be used instead, see
    [Python Initialization Configuration](init_config.html#init-config).

    Set by the [`-O`](../using/cmdline.html#cmdoption-O) option and the [`PYTHONOPTIMIZE`](../using/cmdline.html#envvar-PYTHONOPTIMIZE) environment
    variable.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_QuietFlag[Â¶](#c.Py_QuietFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.quiet`](init_config.html#c.PyConfig.quiet "PyConfig.quiet") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Donât display the copyright and version messages even in interactive mode.

    Set by the [`-q`](../using/cmdline.html#cmdoption-q) option.

    Added in version 3.2.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_UnbufferedStdioFlag[Â¶](#c.Py_UnbufferedStdioFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.buffered_stdio`](init_config.html#c.PyConfig.buffered_stdio "PyConfig.buffered_stdio") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Force the stdout and stderr streams to be unbuffered.

    Set by the [`-u`](../using/cmdline.html#cmdoption-u) option and the [`PYTHONUNBUFFERED`](../using/cmdline.html#envvar-PYTHONUNBUFFERED)
    environment variable.

    Deprecated since version 3.12, will be removed in version 3.15.

int Py\_VerboseFlag[Â¶](#c.Py_VerboseFlag "Link to this definition")
:   This API is kept for backward compatibility: setting
    [`PyConfig.verbose`](init_config.html#c.PyConfig.verbose "PyConfig.verbose") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Print a message each time a module is initialized, showing the place
    (filename or built-in module) from which it is loaded. If greater or equal
    to `2`, print a message for each file that is checked for when
    searching for a module. Also provides information on module cleanup at exit.

    Set by the [`-v`](../using/cmdline.html#cmdoption-v) option and the [`PYTHONVERBOSE`](../using/cmdline.html#envvar-PYTHONVERBOSE) environment
    variable.

    Deprecated since version 3.12, will be removed in version 3.15.

## Initializing and finalizing the interpreter[Â¶](#initializing-and-finalizing-the-interpreter "Link to this heading")

void Py\_Initialize()[Â¶](#c.Py_Initialize "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Initialize the Python interpreter. In an application embedding Python,
    this should be called before using any other Python/C API functions; see
    [Before Python Initialization](#pre-init-safe) for the few exceptions.

    This initializes the table of loaded modules (`sys.modules`), and creates
    the fundamental modules [`builtins`](../library/builtins.html#module-builtins "builtins: The module that provides the built-in namespace."), [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") and [`sys`](../library/sys.html#module-sys "sys: Access system-specific parameters and functions.").
    It also initializes the module search path (`sys.path`). It does not set
    `sys.argv`; use the [Python Initialization Configuration](init_config.html#init-config)
    API for that. This is a no-op when called for a second time (without calling
    [`Py_FinalizeEx()`](#c.Py_FinalizeEx "Py_FinalizeEx") first). There is no return value; it is a fatal
    error if the initialization fails.

    Use [`Py_InitializeFromConfig()`](#c.Py_InitializeFromConfig "Py_InitializeFromConfig") to customize the
    [Python Initialization Configuration](init_config.html#init-config).

    Note

    On Windows, changes the console mode from `O_TEXT` to `O_BINARY`,
    which will also affect non-Python uses of the console using the C Runtime.

void Py\_InitializeEx(int initsigs)[Â¶](#c.Py_InitializeEx "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This function works like [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize") if *initsigs* is `1`. If
    *initsigs* is `0`, it skips initialization registration of signal handlers,
    which may be useful when CPython is embedded as part of a larger application.

    Use [`Py_InitializeFromConfig()`](#c.Py_InitializeFromConfig "Py_InitializeFromConfig") to customize the
    [Python Initialization Configuration](init_config.html#init-config).

[PyStatus](init_config.html#c.PyStatus "PyStatus") Py\_InitializeFromConfig(const [PyConfig](init_config.html#c.PyConfig "PyConfig") \*config)[Â¶](#c.Py_InitializeFromConfig "Link to this definition")
:   Initialize Python from *config* configuration, as described in
    [Initialization with PyConfig](init_config.html#init-from-config).

    See the [Python Initialization Configuration](init_config.html#init-config) section for details on pre-initializing the
    interpreter, populating the runtime configuration structure, and querying
    the returned status structure.

int Py\_IsInitialized()[Â¶](#c.Py_IsInitialized "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return true (nonzero) when the Python interpreter has been initialized, false
    (zero) if not. After [`Py_FinalizeEx()`](#c.Py_FinalizeEx "Py_FinalizeEx") is called, this returns false until
    [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize") is called again.

int Py\_IsFinalizing()[Â¶](#c.Py_IsFinalizing "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Return true (non-zero) if the main Python interpreter is
    [shutting down](../glossary.html#term-interpreter-shutdown). Return false (zero) otherwise.

    Added in version 3.13.

int Py\_FinalizeEx()[Â¶](#c.Py_FinalizeEx "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.6.*

    Undo all initializations made by [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize") and subsequent use of
    Python/C API functions, and destroy all sub-interpreters (see
    [`Py_NewInterpreter()`](subinterpreters.html#c.Py_NewInterpreter "Py_NewInterpreter") below) that were created and not yet destroyed since
    the last call to `Py_Initialize()`. This is a no-op when called for a second
    time (without calling `Py_Initialize()` again first).

    Since this is the reverse of [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), it should be called
    in the same thread with the same interpreter active. That means
    the main thread and the main interpreter.
    This should never be called while [`Py_RunMain()`](#c.Py_RunMain "Py_RunMain") is running.

    Normally the return value is `0`.
    If there were errors during finalization (flushing buffered data),
    `-1` is returned.

    Note that Python will do a best effort at freeing all memory allocated by the Python
    interpreter. Therefore, any C-Extension should make sure to correctly clean up all
    of the previously allocated PyObjects before using them in subsequent calls to
    [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"). Otherwise it could introduce vulnerabilities and incorrect
    behavior.

    This function is provided for a number of reasons. An embedding application
    might want to restart Python without having to restart the application itself.
    An application that has loaded the Python interpreter from a dynamically
    loadable library (or DLL) might want to free all memory allocated by Python
    before unloading the DLL. During a hunt for memory leaks in an application a
    developer might want to free all memory allocated by Python before exiting from
    the application.

    **Bugs and caveats:** The destruction of modules and objects in modules is done
    in random order; this may cause destructors ([`__del__()`](../reference/datamodel.html#object.__del__ "object.__del__") methods) to fail
    when they depend on other objects (even functions) or modules. Dynamically
    loaded extension modules loaded by Python are not unloaded. Small amounts of
    memory allocated by the Python interpreter may not be freed (if you find a leak,
    please report it). Memory tied up in circular references between objects is not
    freed. Interned strings will all be deallocated regardless of their reference count.
    Some memory allocated by extension modules may not be freed. Some extensions may not
    work properly if their initialization routine is called more than once; this can
    happen if an application calls [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize") and [`Py_FinalizeEx()`](#c.Py_FinalizeEx "Py_FinalizeEx")
    more than once. `Py_FinalizeEx()` must not be called recursively from
    within itself. Therefore, it must not be called by any code that may be run
    as part of the interpreter shutdown process, such as [`atexit`](../library/atexit.html#module-atexit "atexit: Register and execute cleanup functions.")
    handlers, object finalizers, or any code that may be run while flushing the
    stdout and stderr files.

    Raises an [auditing event](../library/sys.html#auditing) `cpython._PySys_ClearAuditHooks` with no arguments.

    Added in version 3.6.

void Py\_Finalize()[Â¶](#c.Py_Finalize "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This is a backwards-compatible version of [`Py_FinalizeEx()`](#c.Py_FinalizeEx "Py_FinalizeEx") that
    disregards the return value.

int Py\_BytesMain(int argc, char \*\*argv)[Â¶](#c.Py_BytesMain "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

    Similar to [`Py_Main()`](#c.Py_Main "Py_Main") but *argv* is an array of bytes strings,
    allowing the calling application to delegate the text decoding step to
    the CPython runtime.

    Added in version 3.8.

int Py\_Main(int argc, wchar\_t \*\*argv)[Â¶](#c.Py_Main "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The main program for the standard interpreter, encapsulating a full
    initialization/finalization cycle, as well as additional
    behaviour to implement reading configurations settings from the environment
    and command line, and then executing `__main__` in accordance with
    [Command line](../using/cmdline.html#using-on-cmdline).

    This is made available for programs which wish to support the full CPython
    command line interface, rather than just embedding a Python runtime in a
    larger application.

    The *argc* and *argv* parameters are similar to those which are passed to a
    C programâs `main()` function, except that the *argv* entries are first
    converted to `wchar_t` using [`Py_DecodeLocale()`](sys.html#c.Py_DecodeLocale "Py_DecodeLocale"). It is also
    important to note that the argument list entries may be modified to point to
    strings other than those passed in (however, the contents of the strings
    pointed to by the argument list are not modified).

    The return value is `2` if the argument list does not represent a valid
    Python command line, and otherwise the same as [`Py_RunMain()`](#c.Py_RunMain "Py_RunMain").

    In terms of the CPython runtime configuration APIs documented in the
    [runtime configuration](init_config.html#init-config) section (and without accounting
    for error handling), `Py_Main` is approximately equivalent to:

    ```
    PyConfig config;
    PyConfig_InitPythonConfig(&config);
    PyConfig_SetArgv(&config, argc, argv);
    Py_InitializeFromConfig(&config);
    PyConfig_Clear(&config);

    Py_RunMain();
    ```

    In normal usage, an embedding application will call this function
    *instead* of calling [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), [`Py_InitializeEx()`](#c.Py_InitializeEx "Py_InitializeEx") or
    [`Py_InitializeFromConfig()`](#c.Py_InitializeFromConfig "Py_InitializeFromConfig") directly, and all settings will be applied
    as described elsewhere in this documentation. If this function is instead
    called *after* a preceding runtime initialization API call, then exactly
    which environmental and command line configuration settings will be updated
    is version dependent (as it depends on which settings correctly support
    being modified after they have already been set once when the runtime was
    first initialized).

int Py\_RunMain(void)[Â¶](#c.Py_RunMain "Link to this definition")
:   Executes the main module in a fully configured CPython runtime.

    Executes the command ([`PyConfig.run_command`](init_config.html#c.PyConfig.run_command "PyConfig.run_command")), the script
    ([`PyConfig.run_filename`](init_config.html#c.PyConfig.run_filename "PyConfig.run_filename")) or the module
    ([`PyConfig.run_module`](init_config.html#c.PyConfig.run_module "PyConfig.run_module")) specified on the command line or in the
    configuration. If none of these values are set, runs the interactive Python
    prompt (REPL) using the `__main__` moduleâs global namespace.

    If [`PyConfig.inspect`](init_config.html#c.PyConfig.inspect "PyConfig.inspect") is not set (the default), the return value
    will be `0` if the interpreter exits normally (that is, without raising
    an exception), the exit status of an unhandled [`SystemExit`](../library/exceptions.html#SystemExit "SystemExit"), or `1`
    for any other unhandled exception.

    If [`PyConfig.inspect`](init_config.html#c.PyConfig.inspect "PyConfig.inspect") is set (such as when the [`-i`](../using/cmdline.html#cmdoption-i) option
    is used), rather than returning when the interpreter exits, execution will
    instead resume in an interactive Python prompt (REPL) using the `__main__`
    moduleâs global namespace. If the interpreter exited with an exception, it
    is immediately raised in the REPL session. The function return value is
    then determined by the way the *REPL session* terminates: `0`, `1`, or
    the status of a [`SystemExit`](../library/exceptions.html#SystemExit "SystemExit"), as specified above.

    This function always finalizes the Python interpreter before it returns.

    See [Python Configuration](init_config.html#init-python-config) for an example of a
    customized Python that always runs in isolated mode using
    [`Py_RunMain()`](#c.Py_RunMain "Py_RunMain").

int PyUnstable\_AtExit([PyInterpreterState](subinterpreters.html#c.PyInterpreterState "PyInterpreterState") \*interp, void (\*func)(void\*), void \*data)[Â¶](#c.PyUnstable_AtExit "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Register an [`atexit`](../library/atexit.html#module-atexit "atexit: Register and execute cleanup functions.") callback for the target interpreter *interp*.
    This is similar to [`Py_AtExit()`](sys.html#c.Py_AtExit "Py_AtExit"), but takes an explicit interpreter and
    data pointer for the callback.

    There must be an [attached thread state](../glossary.html#term-attached-thread-state) for *interp*.

    Added in version 3.13.

## Cautions regarding runtime finalization[Â¶](#cautions-regarding-runtime-finalization "Link to this heading")

In the late stage of [interpreter shutdown](../glossary.html#term-interpreter-shutdown), after attempting to wait for
non-daemon threads to exit (though this can be interrupted by
[`KeyboardInterrupt`](../library/exceptions.html#KeyboardInterrupt "KeyboardInterrupt")) and running the [`atexit`](../library/atexit.html#module-atexit "atexit: Register and execute cleanup functions.") functions, the runtime
is marked as *finalizing*: [`Py_IsFinalizing()`](#c.Py_IsFinalizing "Py_IsFinalizing") and
[`sys.is_finalizing()`](../library/sys.html#sys.is_finalizing "sys.is_finalizing") return true. At this point, only the *finalization
thread* that initiated finalization (typically the main thread) is allowed to
acquire the [GIL](../glossary.html#term-GIL).

If any thread, other than the finalization thread, attempts to attach a [thread state](../glossary.html#term-thread-state)
during finalization, either explicitly or
implicitly, the thread enters **a permanently blocked state**
where it remains until the program exits. In most cases this is harmless, but this can result
in deadlock if a later stage of finalization attempts to acquire a lock owned by the
blocked thread, or otherwise waits on the blocked thread.

Gross? Yes. This prevents random crashes and/or unexpectedly skipped C++
finalizations further up the call stack when such threads were forcibly exited
here in CPython 3.13 and earlier. The CPython runtime [thread state](../glossary.html#term-thread-state) C APIs
have never had any error reporting or handling expectations at thread state
attachment time that wouldâve allowed for graceful exit from this situation. Changing that
would require new stable C APIs and rewriting the majority of C code in the
CPython ecosystem to use those with error handling.

## Process-wide parameters[Â¶](#process-wide-parameters "Link to this heading")

void Py\_SetProgramName(const wchar\_t \*name)[Â¶](#c.Py_SetProgramName "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This API is kept for backward compatibility: setting
    [`PyConfig.program_name`](init_config.html#c.PyConfig.program_name "PyConfig.program_name") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    This function should be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize") is called for
    the first time, if it is called at all. It tells the interpreter the value
    of the `argv[0]` argument to the `main()` function of the program
    (converted to wide characters).
    This is used by [`Py_GetPath()`](#c.Py_GetPath "Py_GetPath") and some other functions below to find
    the Python run-time libraries relative to the interpreter executable. The
    default value is `'python'`. The argument should point to a
    zero-terminated wide character string in static storage whose contents will not
    change for the duration of the programâs execution. No code in the Python
    interpreter will change the contents of this storage.

    Use [`Py_DecodeLocale()`](sys.html#c.Py_DecodeLocale "Py_DecodeLocale") to decode a bytes string to get a
    wchar\_t\* string.

    Deprecated since version 3.11, will be removed in version 3.15.

wchar\_t \*Py\_GetProgramName()[Â¶](#c.Py_GetProgramName "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the program name set with [`PyConfig.program_name`](init_config.html#c.PyConfig.program_name "PyConfig.program_name"), or the default.
    The returned string points into static storage; the caller should not modify its
    value.

    This function should not be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), otherwise
    it returns `NULL`.

    Changed in version 3.10: It now returns `NULL` if called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize").

    Deprecated since version 3.13, will be removed in version 3.15: Use [`PyConfig_Get("executable")`](init_config.html#c.PyConfig_Get "PyConfig_Get")
    ([`sys.executable`](../library/sys.html#sys.executable "sys.executable")) instead.

wchar\_t \*Py\_GetPrefix()[Â¶](#c.Py_GetPrefix "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the *prefix* for installed platform-independent files. This is derived
    through a number of complicated rules from the program name set with
    [`PyConfig.program_name`](init_config.html#c.PyConfig.program_name "PyConfig.program_name") and some environment variables; for example, if the
    program name is `'/usr/local/bin/python'`, the prefix is `'/usr/local'`. The
    returned string points into static storage; the caller should not modify its
    value. This corresponds to the **prefix** variable in the top-level
    `Makefile` and the [`--prefix`](../using/configure.html#cmdoption-prefix) argument to the **configure**
    script at build time. The value is available to Python code as `sys.base_prefix`.
    It is only useful on Unix. See also the next function.

    This function should not be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), otherwise
    it returns `NULL`.

    Changed in version 3.10: It now returns `NULL` if called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize").

    Deprecated since version 3.13, will be removed in version 3.15: Use [`PyConfig_Get("base_prefix")`](init_config.html#c.PyConfig_Get "PyConfig_Get")
    ([`sys.base_prefix`](../library/sys.html#sys.base_prefix "sys.base_prefix")) instead. Use `PyConfig_Get("prefix")` ([`sys.prefix`](../library/sys.html#sys.prefix "sys.prefix")) if [virtual environments](../library/venv.html#venv-def) need to be handled.

wchar\_t \*Py\_GetExecPrefix()[Â¶](#c.Py_GetExecPrefix "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the *exec-prefix* for installed platform-*dependent* files. This is
    derived through a number of complicated rules from the program name set with
    [`PyConfig.program_name`](init_config.html#c.PyConfig.program_name "PyConfig.program_name") and some environment variables; for example, if the
    program name is `'/usr/local/bin/python'`, the exec-prefix is
    `'/usr/local'`. The returned string points into static storage; the caller
    should not modify its value. This corresponds to the **exec\_prefix**
    variable in the top-level `Makefile` and the `--exec-prefix`
    argument to the **configure** script at build time. The value is
    available to Python code as `sys.base_exec_prefix`. It is only useful on
    Unix.

    Background: The exec-prefix differs from the prefix when platform dependent
    files (such as executables and shared libraries) are installed in a different
    directory tree. In a typical installation, platform dependent files may be
    installed in the `/usr/local/plat` subtree while platform independent may
    be installed in `/usr/local`.

    Generally speaking, a platform is a combination of hardware and software
    families, e.g. Sparc machines running the Solaris 2.x operating system are
    considered the same platform, but Intel machines running Solaris 2.x are another
    platform, and Intel machines running Linux are yet another platform. Different
    major revisions of the same operating system generally also form different
    platforms. Non-Unix operating systems are a different story; the installation
    strategies on those systems are so different that the prefix and exec-prefix are
    meaningless, and set to the empty string. Note that compiled Python bytecode
    files are platform independent (but not independent from the Python version by
    which they were compiled!).

    System administrators will know how to configure the **mount** or
    **automount** programs to share `/usr/local` between platforms
    while having `/usr/local/plat` be a different filesystem for each
    platform.

    This function should not be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), otherwise
    it returns `NULL`.

    Changed in version 3.10: It now returns `NULL` if called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize").

    Deprecated since version 3.13, will be removed in version 3.15: Use [`PyConfig_Get("base_exec_prefix")`](init_config.html#c.PyConfig_Get "PyConfig_Get")
    ([`sys.base_exec_prefix`](../library/sys.html#sys.base_exec_prefix "sys.base_exec_prefix")) instead. Use
    `PyConfig_Get("exec_prefix")`
    ([`sys.exec_prefix`](../library/sys.html#sys.exec_prefix "sys.exec_prefix")) if [virtual environments](../library/venv.html#venv-def) need
    to be handled.

wchar\_t \*Py\_GetProgramFullPath()[Â¶](#c.Py_GetProgramFullPath "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the full program name of the Python executable; this is computed as a
    side-effect of deriving the default module search path from the program name
    (set by [`PyConfig.program_name`](init_config.html#c.PyConfig.program_name "PyConfig.program_name")). The returned string points into
    static storage; the caller should not modify its value. The value is available
    to Python code as `sys.executable`.

    This function should not be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), otherwise
    it returns `NULL`.

    Changed in version 3.10: It now returns `NULL` if called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize").

    Deprecated since version 3.13, will be removed in version 3.15: Use [`PyConfig_Get("executable")`](init_config.html#c.PyConfig_Get "PyConfig_Get")
    ([`sys.executable`](../library/sys.html#sys.executable "sys.executable")) instead.

wchar\_t \*Py\_GetPath()[Â¶](#c.Py_GetPath "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the default module search path; this is computed from the program name
    (set by [`PyConfig.program_name`](init_config.html#c.PyConfig.program_name "PyConfig.program_name")) and some environment variables.
    The returned string consists of a series of directory names separated by a
    platform dependent delimiter character. The delimiter character is `':'`
    on Unix and macOS, `';'` on Windows. The returned string points into
    static storage; the caller should not modify its value. The list
    [`sys.path`](../library/sys.html#sys.path "sys.path") is initialized with this value on interpreter startup; it
    can be (and usually is) modified later to change the search path for loading
    modules.

    This function should not be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), otherwise
    it returns `NULL`.

    Changed in version 3.10: It now returns `NULL` if called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize").

    Deprecated since version 3.13, will be removed in version 3.15: Use [`PyConfig_Get("module_search_paths")`](init_config.html#c.PyConfig_Get "PyConfig_Get")
    ([`sys.path`](../library/sys.html#sys.path "sys.path")) instead.

const char \*Py\_GetVersion()[Â¶](#c.Py_GetVersion "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the version of this Python interpreter. This is a string that looks
    something like

    ```
    "3.0a5+ (py3k:63103M, May 12 2008, 00:53:55) \n[GCC 4.2.3]"
    ```

    The first word (up to the first space character) is the current Python version;
    the first characters are the major and minor version separated by a
    period. The returned string points into static storage; the caller should not
    modify its value. The value is available to Python code as [`sys.version`](../library/sys.html#sys.version "sys.version").

    See also the [`Py_Version`](apiabiversion.html#c.Py_Version "Py_Version") constant.

const char \*Py\_GetPlatform()[Â¶](#c.Py_GetPlatform "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the platform identifier for the current platform. On Unix, this is
    formed from the âofficialâ name of the operating system, converted to lower
    case, followed by the major revision number; e.g., for Solaris 2.x, which is
    also known as SunOS 5.x, the value is `'sunos5'`. On macOS, it is
    `'darwin'`. On Windows, it is `'win'`. The returned string points into
    static storage; the caller should not modify its value. The value is available
    to Python code as `sys.platform`.

const char \*Py\_GetCopyright()[Â¶](#c.Py_GetCopyright "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the official copyright string for the current Python version, for example

    `'Copyright 1991-1995 Stichting Mathematisch Centrum, Amsterdam'`

    The returned string points into static storage; the caller should not modify its
    value. The value is available to Python code as `sys.copyright`.

const char \*Py\_GetCompiler()[Â¶](#c.Py_GetCompiler "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return an indication of the compiler used to build the current Python version,
    in square brackets, for example:

    ```
    "[GCC 2.7.2.2]"
    ```

    The returned string points into static storage; the caller should not modify its
    value. The value is available to Python code as part of the variable
    `sys.version`.

const char \*Py\_GetBuildInfo()[Â¶](#c.Py_GetBuildInfo "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return information about the sequence number and build date and time of the
    current Python interpreter instance, for example

    ```
    "#67, Aug  1 1997, 22:34:28"
    ```

    The returned string points into static storage; the caller should not modify its
    value. The value is available to Python code as part of the variable
    `sys.version`.

void PySys\_SetArgvEx(int argc, wchar\_t \*\*argv, int updatepath)[Â¶](#c.PySys_SetArgvEx "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This API is kept for backward compatibility: setting
    [`PyConfig.argv`](init_config.html#c.PyConfig.argv "PyConfig.argv"), [`PyConfig.parse_argv`](init_config.html#c.PyConfig.parse_argv "PyConfig.parse_argv") and
    [`PyConfig.safe_path`](init_config.html#c.PyConfig.safe_path "PyConfig.safe_path") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Set [`sys.argv`](../library/sys.html#sys.argv "sys.argv") based on *argc* and *argv*. These parameters are
    similar to those passed to the programâs `main()` function with the
    difference that the first entry should refer to the script file to be
    executed rather than the executable hosting the Python interpreter. If there
    isnât a script that will be run, the first entry in *argv* can be an empty
    string. If this function fails to initialize `sys.argv`, a fatal
    condition is signalled using [`Py_FatalError()`](sys.html#c.Py_FatalError "Py_FatalError").

    If *updatepath* is zero, this is all the function does. If *updatepath*
    is non-zero, the function also modifies [`sys.path`](../library/sys.html#sys.path "sys.path") according to the
    following algorithm:

    * If the name of an existing script is passed in `argv[0]`, the absolute
      path of the directory where the script is located is prepended to
      [`sys.path`](../library/sys.html#sys.path "sys.path").
    * Otherwise (that is, if *argc* is `0` or `argv[0]` doesnât point
      to an existing file name), an empty string is prepended to
      [`sys.path`](../library/sys.html#sys.path "sys.path"), which is the same as prepending the current working
      directory (`"."`).

    Use [`Py_DecodeLocale()`](sys.html#c.Py_DecodeLocale "Py_DecodeLocale") to decode a bytes string to get a
    wchar\_t\* string.

    See also [`PyConfig.orig_argv`](init_config.html#c.PyConfig.orig_argv "PyConfig.orig_argv") and [`PyConfig.argv`](init_config.html#c.PyConfig.argv "PyConfig.argv")
    members of the [Python Initialization Configuration](init_config.html#init-config).

    Note

    It is recommended that applications embedding the Python interpreter
    for purposes other than executing a single script pass `0` as *updatepath*,
    and update [`sys.path`](../library/sys.html#sys.path "sys.path") themselves if desired.
    See [**CVE 2008-5983**](https://www.cve.org/CVERecord?id=CVE-2008-5983).

    On versions before 3.1.3, you can achieve the same effect by manually
    popping the first [`sys.path`](../library/sys.html#sys.path "sys.path") element after having called
    [`PySys_SetArgv()`](#c.PySys_SetArgv "PySys_SetArgv"), for example using:

    ```
    PyRun_SimpleString("import sys; sys.path.pop(0)\n");
    ```

    Added in version 3.1.3.

    Deprecated since version 3.11, will be removed in version 3.15.

void PySys\_SetArgv(int argc, wchar\_t \*\*argv)[Â¶](#c.PySys_SetArgv "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This API is kept for backward compatibility: setting
    [`PyConfig.argv`](init_config.html#c.PyConfig.argv "PyConfig.argv") and [`PyConfig.parse_argv`](init_config.html#c.PyConfig.parse_argv "PyConfig.parse_argv") should be used
    instead, see [Python Initialization Configuration](init_config.html#init-config).

    This function works like [`PySys_SetArgvEx()`](#c.PySys_SetArgvEx "PySys_SetArgvEx") with *updatepath* set
    to `1` unless the **python** interpreter was started with the
    [`-I`](../using/cmdline.html#cmdoption-I).

    Use [`Py_DecodeLocale()`](sys.html#c.Py_DecodeLocale "Py_DecodeLocale") to decode a bytes string to get a
    wchar\_t\* string.

    See also [`PyConfig.orig_argv`](init_config.html#c.PyConfig.orig_argv "PyConfig.orig_argv") and [`PyConfig.argv`](init_config.html#c.PyConfig.argv "PyConfig.argv")
    members of the [Python Initialization Configuration](init_config.html#init-config).

    Changed in version 3.4: The *updatepath* value depends on [`-I`](../using/cmdline.html#cmdoption-I).

    Deprecated since version 3.11, will be removed in version 3.15.

void Py\_SetPythonHome(const wchar\_t \*home)[Â¶](#c.Py_SetPythonHome "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This API is kept for backward compatibility: setting
    [`PyConfig.home`](init_config.html#c.PyConfig.home "PyConfig.home") should be used instead, see [Python
    Initialization Configuration](init_config.html#init-config).

    Set the default âhomeâ directory, that is, the location of the standard
    Python libraries. See [`PYTHONHOME`](../using/cmdline.html#envvar-PYTHONHOME) for the meaning of the
    argument string.

    The argument should point to a zero-terminated character string in static
    storage whose contents will not change for the duration of the programâs
    execution. No code in the Python interpreter will change the contents of
    this storage.

    Use [`Py_DecodeLocale()`](sys.html#c.Py_DecodeLocale "Py_DecodeLocale") to decode a bytes string to get a
    wchar\_t\* string.

    Deprecated since version 3.11, will be removed in version 3.15.

wchar\_t \*Py\_GetPythonHome()[Â¶](#c.Py_GetPythonHome "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the default âhomeâ, that is, the value set by
    [`PyConfig.home`](init_config.html#c.PyConfig.home "PyConfig.home"), or the value of the [`PYTHONHOME`](../using/cmdline.html#envvar-PYTHONHOME)
    environment variable if it is set.

    This function should not be called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize"), otherwise
    it returns `NULL`.

    Changed in version 3.10: It now returns `NULL` if called before [`Py_Initialize()`](#c.Py_Initialize "Py_Initialize").

    Deprecated since version 3.13, will be removed in version 3.15: Use [`PyConfig_Get("home")`](init_config.html#c.PyConfig_Get "PyConfig_Get") or the
    [`PYTHONHOME`](../using/cmdline.html#envvar-PYTHONHOME) environment variable instead.