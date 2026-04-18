# Multiple interpreters in a Python process[Â¶](#multiple-interpreters-in-a-python-process "Link to this heading")

While in most uses, you will only embed a single Python interpreter, there
are cases where you need to create several independent interpreters in the
same process and perhaps even in the same thread. Sub-interpreters allow
you to do that.

The âmainâ interpreter is the first one created when the runtime initializes.
It is usually the only Python interpreter in a process. Unlike sub-interpreters,
the main interpreter has unique process-global responsibilities like signal
handling. It is also responsible for execution during runtime initialization and
is usually the active interpreter during runtime finalization. The
[`PyInterpreterState_Main()`](#c.PyInterpreterState_Main "PyInterpreterState_Main") function returns a pointer to its state.

You can switch between sub-interpreters using the [`PyThreadState_Swap()`](threads.html#c.PyThreadState_Swap "PyThreadState_Swap")
function. You can create and destroy them using the following functions:

type PyInterpreterConfig[Â¶](#c.PyInterpreterConfig "Link to this definition")
:   Structure containing most parameters to configure a sub-interpreter.
    Its values are used only in [`Py_NewInterpreterFromConfig()`](#c.Py_NewInterpreterFromConfig "Py_NewInterpreterFromConfig") and
    never modified by the runtime.

    Added in version 3.12.

    Structure fields:

    int use\_main\_obmalloc[Â¶](#c.PyInterpreterConfig.use_main_obmalloc "Link to this definition")
    :   If this is `0` then the sub-interpreter will use its own
        âobjectâ allocator state.
        Otherwise it will use (share) the main interpreterâs.

        If this is `0` then
        [`check_multi_interp_extensions`](#c.PyInterpreterConfig.check_multi_interp_extensions "PyInterpreterConfig.check_multi_interp_extensions")
        must be `1` (non-zero).
        If this is `1` then [`gil`](#c.PyInterpreterConfig.gil "PyInterpreterConfig.gil")
        must not be [`PyInterpreterConfig_OWN_GIL`](#c.PyInterpreterConfig_OWN_GIL "PyInterpreterConfig_OWN_GIL").

    int allow\_fork[Â¶](#c.PyInterpreterConfig.allow_fork "Link to this definition")
    :   If this is `0` then the runtime will not support forking the
        process in any thread where the sub-interpreter is currently active.
        Otherwise fork is unrestricted.

        Note that the [`subprocess`](../library/subprocess.html#module-subprocess "subprocess: Subprocess management.") module still works
        when fork is disallowed.

    int allow\_exec[Â¶](#c.PyInterpreterConfig.allow_exec "Link to this definition")
    :   If this is `0` then the runtime will not support replacing the
        current process via exec (e.g. [`os.execv()`](../library/os.html#os.execv "os.execv")) in any thread
        where the sub-interpreter is currently active.
        Otherwise exec is unrestricted.

        Note that the [`subprocess`](../library/subprocess.html#module-subprocess "subprocess: Subprocess management.") module still works
        when exec is disallowed.

    int allow\_threads[Â¶](#c.PyInterpreterConfig.allow_threads "Link to this definition")
    :   If this is `0` then the sub-interpreterâs [`threading`](../library/threading.html#module-threading "threading: Thread-based parallelism.") module
        wonât create threads.
        Otherwise threads are allowed.

    int allow\_daemon\_threads[Â¶](#c.PyInterpreterConfig.allow_daemon_threads "Link to this definition")
    :   If this is `0` then the sub-interpreterâs [`threading`](../library/threading.html#module-threading "threading: Thread-based parallelism.") module
        wonât create daemon threads.
        Otherwise daemon threads are allowed (as long as
        [`allow_threads`](#c.PyInterpreterConfig.allow_threads "PyInterpreterConfig.allow_threads") is non-zero).

    int check\_multi\_interp\_extensions[Â¶](#c.PyInterpreterConfig.check_multi_interp_extensions "Link to this definition")
    :   If this is `0` then all extension modules may be imported,
        including legacy (single-phase init) modules,
        in any thread where the sub-interpreter is currently active.
        Otherwise only multi-phase init extension modules
        (see [**PEP 489**](https://peps.python.org/pep-0489/)) may be imported.
        (Also see [`Py_mod_multiple_interpreters`](module.html#c.Py_mod_multiple_interpreters "Py_mod_multiple_interpreters").)

        This must be `1` (non-zero) if
        [`use_main_obmalloc`](#c.PyInterpreterConfig.use_main_obmalloc "PyInterpreterConfig.use_main_obmalloc") is `0`.

    int gil[Â¶](#c.PyInterpreterConfig.gil "Link to this definition")
    :   This determines the operation of the GIL for the sub-interpreter.
        It may be one of the following:

        PyInterpreterConfig\_DEFAULT\_GIL[Â¶](#c.PyInterpreterConfig_DEFAULT_GIL "Link to this definition")
        :   Use the default selection ([`PyInterpreterConfig_SHARED_GIL`](#c.PyInterpreterConfig_SHARED_GIL "PyInterpreterConfig_SHARED_GIL")).

        PyInterpreterConfig\_SHARED\_GIL[Â¶](#c.PyInterpreterConfig_SHARED_GIL "Link to this definition")
        :   Use (share) the main interpreterâs GIL.

        PyInterpreterConfig\_OWN\_GIL[Â¶](#c.PyInterpreterConfig_OWN_GIL "Link to this definition")
        :   Use the sub-interpreterâs own GIL.

        If this is [`PyInterpreterConfig_OWN_GIL`](#c.PyInterpreterConfig_OWN_GIL "PyInterpreterConfig_OWN_GIL") then
        [`PyInterpreterConfig.use_main_obmalloc`](#c.PyInterpreterConfig.use_main_obmalloc "PyInterpreterConfig.use_main_obmalloc") must be `0`.

[PyStatus](init_config.html#c.PyStatus "PyStatus") Py\_NewInterpreterFromConfig([PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*\*tstate\_p, const [PyInterpreterConfig](#c.PyInterpreterConfig "PyInterpreterConfig") \*config)[Â¶](#c.Py_NewInterpreterFromConfig "Link to this definition")
:   Create a new sub-interpreter. This is an (almost) totally separate environment
    for the execution of Python code. In particular, the new interpreter has
    separate, independent versions of all imported modules, including the
    fundamental modules [`builtins`](../library/builtins.html#module-builtins "builtins: The module that provides the built-in namespace."), [`__main__`](../library/__main__.html#module-__main__ "__main__: The environment where top-level code is run. Covers command-line interfaces, import-time behavior, and ``__name__ == '__main__'``.") and [`sys`](../library/sys.html#module-sys "sys: Access system-specific parameters and functions."). The
    table of loaded modules (`sys.modules`) and the module search path
    (`sys.path`) are also separate. The new environment has no `sys.argv`
    variable. It has new standard I/O stream file objects `sys.stdin`,
    `sys.stdout` and `sys.stderr` (however these refer to the same underlying
    file descriptors).

    The given *config* controls the options with which the interpreter
    is initialized.

    Upon success, *tstate\_p* will be set to the first [thread state](../glossary.html#term-thread-state)
    created in the new sub-interpreter. This thread state is
    [attached](../glossary.html#term-attached-thread-state).
    Note that no actual thread is created; see the discussion of thread states
    below. If creation of the new interpreter is unsuccessful,
    *tstate\_p* is set to `NULL`;
    no exception is set since the exception state is stored in the
    attached thread state, which might not exist.

    Like all other Python/C API functions, an [attached thread state](../glossary.html#term-attached-thread-state)
    must be present before calling this function, but it might be detached upon
    returning. On success, the returned thread state will be attached.
    If the sub-interpreter is created with its own [GIL](../glossary.html#term-GIL) then the
    attached thread state of the calling interpreter will be detached.
    When the function returns, the new interpreterâs [thread state](../glossary.html#term-thread-state)
    will be attached to the current thread and
    the previous interpreterâs attached thread state will remain detached.

    Added in version 3.12.

    Sub-interpreters are most effective when isolated from each other,
    with certain functionality restricted:

    ```
    PyInterpreterConfig config = {
        .use_main_obmalloc = 0,
        .allow_fork = 0,
        .allow_exec = 0,
        .allow_threads = 1,
        .allow_daemon_threads = 0,
        .check_multi_interp_extensions = 1,
        .gil = PyInterpreterConfig_OWN_GIL,
    };
    PyThreadState *tstate = NULL;
    PyStatus status = Py_NewInterpreterFromConfig(&tstate, &config);
    if (PyStatus_Exception(status)) {
        Py_ExitStatusException(status);
    }
    ```

    Note that the config is used only briefly and does not get modified.
    During initialization the configâs values are converted into various
    [`PyInterpreterState`](#c.PyInterpreterState "PyInterpreterState") values. A read-only copy of the config
    may be stored internally on the `PyInterpreterState`.

    Extension modules are shared between (sub-)interpreters as follows:

    * For modules using multi-phase initialization,
      e.g. [`PyModule_FromDefAndSpec()`](module.html#c.PyModule_FromDefAndSpec "PyModule_FromDefAndSpec"), a separate module object is
      created and initialized for each interpreter.
      Only C-level static and global variables are shared between these
      module objects.
    * For modules using legacy
      [single-phase initialization](extension-modules.html#single-phase-initialization),
      e.g. [`PyModule_Create()`](module.html#c.PyModule_Create "PyModule_Create"), the first time a particular extension
      is imported, it is initialized normally, and a (shallow) copy of its
      moduleâs dictionary is squirreled away.
      When the same extension is imported by another (sub-)interpreter, a new
      module is initialized and filled with the contents of this copy; the
      extensionâs `init` function is not called.
      Objects in the moduleâs dictionary thus end up shared across
      (sub-)interpreters, which might cause unwanted behavior (see
      [Bugs and caveats](#bugs-and-caveats) below).

      Note that this is different from what happens when an extension is
      imported after the interpreter has been completely re-initialized by
      calling [`Py_FinalizeEx()`](interp-lifecycle.html#c.Py_FinalizeEx "Py_FinalizeEx") and [`Py_Initialize()`](interp-lifecycle.html#c.Py_Initialize "Py_Initialize"); in that
      case, the extensionâs `initmodule` function *is* called again.
      As with multi-phase initialization, this means that only C-level static
      and global variables are shared between these modules.

[PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*Py\_NewInterpreter(void)[Â¶](#c.Py_NewInterpreter "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Create a new sub-interpreter. This is essentially just a wrapper
    around [`Py_NewInterpreterFromConfig()`](#c.Py_NewInterpreterFromConfig "Py_NewInterpreterFromConfig") with a config that
    preserves the existing behavior. The result is an unisolated
    sub-interpreter that shares the main interpreterâs GIL, allows
    fork/exec, allows daemon threads, and allows single-phase init
    modules.

void Py\_EndInterpreter([PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*tstate)[Â¶](#c.Py_EndInterpreter "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Destroy the (sub-)interpreter represented by the given [thread state](../glossary.html#term-thread-state).
    The given thread state must be [attached](../glossary.html#term-attached-thread-state).
    When the call returns, there will be no attached thread state.
    All thread states associated with this interpreter are destroyed.

    [`Py_FinalizeEx()`](interp-lifecycle.html#c.Py_FinalizeEx "Py_FinalizeEx") will destroy all sub-interpreters that
    havenât been explicitly destroyed at that point.

## A per-interpreter GIL[Â¶](#a-per-interpreter-gil "Link to this heading")

Added in version 3.12.

Using [`Py_NewInterpreterFromConfig()`](#c.Py_NewInterpreterFromConfig "Py_NewInterpreterFromConfig") you can create
a sub-interpreter that is completely isolated from other interpreters,
including having its own GIL. The most important benefit of this
isolation is that such an interpreter can execute Python code without
being blocked by other interpreters or blocking any others. Thus a
single Python process can truly take advantage of multiple CPU cores
when running Python code. The isolation also encourages a different
approach to concurrency than that of just using threads.
(See [**PEP 554**](https://peps.python.org/pep-0554/) and [**PEP 684**](https://peps.python.org/pep-0684/).)

Using an isolated interpreter requires vigilance in preserving that
isolation. That especially means not sharing any objects or mutable
state without guarantees about thread-safety. Even objects that are
otherwise immutable (e.g. `None`, `(1, 5)`) canât normally be shared
because of the refcount. One simple but less-efficient approach around
this is to use a global lock around all use of some state (or object).
Alternately, effectively immutable objects (like integers or strings)
can be made safe in spite of their refcounts by making them [immortal](../glossary.html#term-immortal).
In fact, this has been done for the builtin singletons, small integers,
and a number of other builtin objects.

If you preserve isolation then you will have access to proper multi-core
computing without the complications that come with free-threading.
Failure to preserve isolation will expose you to the full consequences
of free-threading, including races and hard-to-debug crashes.

Aside from that, one of the main challenges of using multiple isolated
interpreters is how to communicate between them safely (not break
isolation) and efficiently. The runtime and stdlib do not provide
any standard approach to this yet. A future stdlib module would help
mitigate the effort of preserving isolation and expose effective tools
for communicating (and sharing) data between interpreters.

## Bugs and caveats[Â¶](#bugs-and-caveats "Link to this heading")

Because sub-interpreters (and the main interpreter) are part of the same
process, the insulation between them isnât perfect â for example, using
low-level file operations like [`os.close()`](../library/os.html#os.close "os.close") they can
(accidentally or maliciously) affect each otherâs open files. Because of the
way extensions are shared between (sub-)interpreters, some extensions may not
work properly; this is especially likely when using single-phase initialization
or (static) global variables.
It is possible to insert objects created in one sub-interpreter into
a namespace of another (sub-)interpreter; this should be avoided if possible.

Special care should be taken to avoid sharing user-defined functions,
methods, instances or classes between sub-interpreters, since import
operations executed by such objects may affect the wrong (sub-)interpreterâs
dictionary of loaded modules. It is equally important to avoid sharing
objects from which the above are reachable.

Also note that combining this functionality with `PyGILState_*` APIs
is delicate, because these APIs assume a bijection between Python thread states
and OS-level threads, an assumption broken by the presence of sub-interpreters.
It is highly recommended that you donât switch sub-interpreters between a pair
of matching [`PyGILState_Ensure()`](threads.html#c.PyGILState_Ensure "PyGILState_Ensure") and [`PyGILState_Release()`](threads.html#c.PyGILState_Release "PyGILState_Release") calls.
Furthermore, extensions (such as [`ctypes`](../library/ctypes.html#module-ctypes "ctypes: A foreign function library for Python.")) using these APIs to allow calling
of Python code from non-Python created threads will probably be broken when using
sub-interpreters.

## High-level APIs[Â¶](#high-level-apis "Link to this heading")

type PyInterpreterState[Â¶](#c.PyInterpreterState "Link to this definition")
:   *Part of the [Limited API](stable.html#stable) (as an opaque struct).*

    This data structure represents the state shared by a number of cooperating
    threads. Threads belonging to the same interpreter share their module
    administration and a few other internal items. There are no public members in
    this structure.

    Threads belonging to different interpreters initially share nothing, except
    process state like available memory, open file descriptors and such. The global
    interpreter lock is also shared by all threads, regardless of to which
    interpreter they belong.

    Changed in version 3.12: [**PEP 684**](https://peps.python.org/pep-0684/) introduced the possibility
    of a [per-interpreter GIL](#per-interpreter-gil).
    See [`Py_NewInterpreterFromConfig()`](#c.Py_NewInterpreterFromConfig "Py_NewInterpreterFromConfig").

[PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*PyInterpreterState\_Get(void)[Â¶](#c.PyInterpreterState_Get "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.9.*

    Get the current interpreter.

    Issue a fatal error if there is no [attached thread state](../glossary.html#term-attached-thread-state).
    It cannot return NULL.

    Added in version 3.9.

int64\_t PyInterpreterState\_GetID([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c.PyInterpreterState_GetID "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Return the interpreterâs unique ID. If there was any error in doing
    so then `-1` is returned and an error is set.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

    Added in version 3.7.

[PyObject](structures.html#c.PyObject "PyObject") \*PyInterpreterState\_GetDict([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c.PyInterpreterState_GetDict "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

    Return a dictionary in which interpreter-specific data may be stored.
    If this function returns `NULL` then no exception has been raised and
    the caller should assume no interpreter-specific dict is available.

    This is not a replacement for [`PyModule_GetState()`](module.html#c.PyModule_GetState "PyModule_GetState"), which
    extensions should use to store interpreter-specific state information.

    The returned dictionary is borrowed from the interpreter and is valid until
    interpreter shutdown.

    Added in version 3.8.

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*\_PyFrameEvalFunction)([PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*tstate, [\_PyInterpreterFrame](frame.html#c._PyInterpreterFrame "_PyInterpreterFrame") \*frame, int throwflag)[Â¶](#c._PyFrameEvalFunction "Link to this definition")
:   Type of a frame evaluation function.

    The *throwflag* parameter is used by the `throw()` method of generators:
    if non-zero, handle the current exception.

    Changed in version 3.9: The function now takes a *tstate* parameter.

    Changed in version 3.11: The *frame* parameter changed from `PyFrameObject*` to `_PyInterpreterFrame*`.

[\_PyFrameEvalFunction](#c._PyFrameEvalFunction "_PyFrameEvalFunction") \_PyInterpreterState\_GetEvalFrameFunc([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c._PyInterpreterState_GetEvalFrameFunc "Link to this definition")
:   Get the frame evaluation function.

    See the [**PEP 523**](https://peps.python.org/pep-0523/) âAdding a frame evaluation API to CPythonâ.

    Added in version 3.9.

void \_PyInterpreterState\_SetEvalFrameFunc([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp, [\_PyFrameEvalFunction](#c._PyFrameEvalFunction "_PyFrameEvalFunction") eval\_frame)[Â¶](#c._PyInterpreterState_SetEvalFrameFunc "Link to this definition")
:   Set the frame evaluation function.

    See the [**PEP 523**](https://peps.python.org/pep-0523/) âAdding a frame evaluation API to CPythonâ.

    Added in version 3.9.

## Low-level APIs[Â¶](#low-level-apis "Link to this heading")

All of the following functions must be called after [`Py_Initialize()`](interp-lifecycle.html#c.Py_Initialize "Py_Initialize").

Changed in version 3.7: [`Py_Initialize()`](interp-lifecycle.html#c.Py_Initialize "Py_Initialize") now initializes the [GIL](../glossary.html#term-GIL)
and sets an [attached thread state](../glossary.html#term-attached-thread-state).

[PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*PyInterpreterState\_New()[Â¶](#c.PyInterpreterState_New "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Create a new interpreter state object. An [attached thread state](../glossary.html#term-attached-thread-state) is not needed,
    but may optionally exist if it is necessary to serialize calls to this
    function.

    Raises an [auditing event](../library/sys.html#auditing) `cpython.PyInterpreterState_New` with no arguments.

void PyInterpreterState\_Clear([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c.PyInterpreterState_Clear "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Reset all information in an interpreter state object. There must be
    an [attached thread state](../glossary.html#term-attached-thread-state) for the interpreter.

    Raises an [auditing event](../library/sys.html#auditing) `cpython.PyInterpreterState_Clear` with no arguments.

void PyInterpreterState\_Delete([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c.PyInterpreterState_Delete "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Destroy an interpreter state object. There **should not** be an
    [attached thread state](../glossary.html#term-attached-thread-state) for the target interpreter. The interpreter
    state must have been reset with a previous call to [`PyInterpreterState_Clear()`](#c.PyInterpreterState_Clear "PyInterpreterState_Clear").

## Advanced debugger support[Â¶](#advanced-debugger-support "Link to this heading")

These functions are only intended to be used by advanced debugging tools.

[PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*PyInterpreterState\_Head()[Â¶](#c.PyInterpreterState_Head "Link to this definition")
:   Return the interpreter state object at the head of the list of all such objects.

[PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*PyInterpreterState\_Main()[Â¶](#c.PyInterpreterState_Main "Link to this definition")
:   Return the main interpreter state object.

[PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*PyInterpreterState\_Next([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c.PyInterpreterState_Next "Link to this definition")
:   Return the next interpreter state object after *interp* from the list of all
    such objects.

[PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*PyInterpreterState\_ThreadHead([PyInterpreterState](#c.PyInterpreterState "PyInterpreterState") \*interp)[Â¶](#c.PyInterpreterState_ThreadHead "Link to this definition")
:   Return the pointer to the first [`PyThreadState`](threads.html#c.PyThreadState "PyThreadState") object in the list of
    threads associated with the interpreter *interp*.

[PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*PyThreadState\_Next([PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*tstate)[Â¶](#c.PyThreadState_Next "Link to this definition")
:   Return the next thread state object after *tstate* from the list of all such
    objects belonging to the same [`PyInterpreterState`](#c.PyInterpreterState "PyInterpreterState") object.