# `trace` â Trace or track Python statement execution[Â¶](#module-trace "Link to this heading")

**Source code:** [Lib/trace.py](https://github.com/python/cpython/tree/3.14/Lib/trace.py)

---

The `trace` module allows you to trace program execution, generate
annotated statement coverage listings, print caller/callee relationships and
list functions executed during a program run. It can be used in another program
or from the command line.

See also

[Coverage.py](https://coverage.readthedocs.io/)
:   A popular third-party coverage tool that provides HTML
    output along with advanced features such as branch coverage.

## Command-Line Usage[Â¶](#command-line-usage "Link to this heading")

The `trace` module can be invoked from the command line. It can be as
simple as

```
python -m trace --count -C . somefile.py ...
```

The above will execute `somefile.py` and generate annotated listings of
all Python modules imported during the execution into the current directory.

--help[Â¶](#cmdoption-trace-help "Link to this definition")
:   Display usage and exit.

--version[Â¶](#cmdoption-trace-version "Link to this definition")
:   Display the version of the module and exit.

Added in version 3.8: Added `--module` option that allows running an executable module.

### Main options[Â¶](#main-options "Link to this heading")

At least one of the following options must be specified when invoking
`trace`. The [`--listfuncs`](#cmdoption-trace-l) option is mutually exclusive with
the [`--trace`](#cmdoption-trace-t) and [`--count`](#cmdoption-trace-c) options. When
`--listfuncs` is provided, neither `--count` nor
`--trace` are accepted, and vice versa.

-c, --count[Â¶](#cmdoption-trace-c "Link to this definition")
:   Produce a set of annotated listing files upon program completion that shows
    how many times each statement was executed. See also
    [`--coverdir`](#cmdoption-trace-C), [`--file`](#cmdoption-trace-f) and
    [`--no-report`](#cmdoption-trace-R) below.

-t, --trace[Â¶](#cmdoption-trace-t "Link to this definition")
:   Display lines as they are executed.

-l, --listfuncs[Â¶](#cmdoption-trace-l "Link to this definition")
:   Display the functions executed by running the program.

-r, --report[Â¶](#cmdoption-trace-r "Link to this definition")
:   Produce an annotated list from an earlier program run that used the
    [`--count`](#cmdoption-trace-c) and [`--file`](#cmdoption-trace-f) option. This does not
    execute any code.

-T, --trackcalls[Â¶](#cmdoption-trace-T "Link to this definition")
:   Display the calling relationships exposed by running the program.

### Modifiers[Â¶](#modifiers "Link to this heading")

-f, --file=<file>[Â¶](#cmdoption-trace-f "Link to this definition")
:   Name of a file to accumulate counts over several tracing runs. Should be
    used with the [`--count`](#cmdoption-trace-c) option.

-C, --coverdir=<dir>[Â¶](#cmdoption-trace-C "Link to this definition")
:   Directory where the report files go. The coverage report for
    `package.module` is written to file `dir/package/module.cover`.

-m, --missing[Â¶](#cmdoption-trace-m "Link to this definition")
:   When generating annotated listings, mark lines which were not executed with
    `>>>>>>`.

-s, --summary[Â¶](#cmdoption-trace-s "Link to this definition")
:   When using [`--count`](#cmdoption-trace-c) or [`--report`](#cmdoption-trace-r), write a brief
    summary to stdout for each file processed.

-R, --no-report[Â¶](#cmdoption-trace-R "Link to this definition")
:   Do not generate annotated listings. This is useful if you intend to make
    several runs with [`--count`](#cmdoption-trace-c), and then produce a single set of
    annotated listings at the end.

-g, --timing[Â¶](#cmdoption-trace-g "Link to this definition")
:   Prefix each line with the time since the program started. Only used while
    tracing.

### Filters[Â¶](#filters "Link to this heading")

These options may be repeated multiple times.

--ignore-module=<mod>[Â¶](#cmdoption-trace-ignore-module "Link to this definition")
:   Ignore each of the given module names and its submodules (if it is a
    package). The argument can be a list of names separated by a comma.

--ignore-dir=<dir>[Â¶](#cmdoption-trace-ignore-dir "Link to this definition")
:   Ignore all modules and packages in the named directory and subdirectories.
    The argument can be a list of directories separated by [`os.pathsep`](os.html#os.pathsep "os.pathsep").

## Programmatic Interface[Â¶](#programmatic-interface "Link to this heading")

*class* trace.Trace(*count=1*, *trace=1*, *countfuncs=0*, *countcallers=0*, *ignoremods=()*, *ignoredirs=()*, *infile=None*, *outfile=None*, *timing=False*)[Â¶](#trace.Trace "Link to this definition")
:   Create an object to trace execution of a single statement or expression. All
    parameters are optional. *count* enables counting of line numbers. *trace*
    enables line execution tracing. *countfuncs* enables listing of the
    functions called during the run. *countcallers* enables call relationship
    tracking. *ignoremods* is a list of modules or packages to ignore.
    *ignoredirs* is a list of directories whose modules or packages should be
    ignored. *infile* is the name of the file from which to read stored count
    information. *outfile* is the name of the file in which to write updated
    count information. *timing* enables a timestamp relative to when tracing was
    started to be displayed.

    run(*cmd*)[Â¶](#trace.Trace.run "Link to this definition")
    :   Execute the command and gather statistics from the execution with
        the current tracing parameters. *cmd* must be a string or code object,
        suitable for passing into [`exec()`](functions.html#exec "exec").

    runctx(*cmd*, *globals=None*, *locals=None*)[Â¶](#trace.Trace.runctx "Link to this definition")
    :   Execute the command and gather statistics from the execution with the
        current tracing parameters, in the defined global and local
        environments. If not defined, *globals* and *locals* default to empty
        dictionaries.

    runfunc(*func*, */*, *\*args*, *\*\*kwds*)[Â¶](#trace.Trace.runfunc "Link to this definition")
    :   Call *func* with the given arguments under control of the `Trace`
        object with the current tracing parameters.

    results()[Â¶](#trace.Trace.results "Link to this definition")
    :   Return a [`CoverageResults`](#trace.CoverageResults "trace.CoverageResults") object that contains the cumulative
        results of all previous calls to `run`, `runctx` and `runfunc`
        for the given `Trace` instance. Does not reset the accumulated
        trace results.

*class* trace.CoverageResults[Â¶](#trace.CoverageResults "Link to this definition")
:   A container for coverage results, created by [`Trace.results()`](#trace.Trace.results "trace.Trace.results"). Should
    not be created directly by the user.

    update(*other*)[Â¶](#trace.CoverageResults.update "Link to this definition")
    :   Merge in data from another `CoverageResults` object.

    write\_results(*show\_missing=True*, *summary=False*, *coverdir=None*, *\**, *ignore\_missing\_files=False*)[Â¶](#trace.CoverageResults.write_results "Link to this definition")
    :   Write coverage results. Set *show\_missing* to show lines that had no
        hits. Set *summary* to include in the output the coverage summary per
        module. *coverdir* specifies the directory into which the coverage
        result files will be output. If `None`, the results for each source
        file are placed in its directory.

        If *ignore\_missing\_files* is `True`, coverage counts for files that no
        longer exist are silently ignored. Otherwise, a missing file will
        raise a [`FileNotFoundError`](exceptions.html#FileNotFoundError "FileNotFoundError").

        Changed in version 3.13: Added *ignore\_missing\_files* parameter.

A simple example demonstrating the use of the programmatic interface:

```
import sys
import trace

# create a Trace object, telling it what to ignore, and whether to
# do tracing or line-counting or both.
tracer = trace.Trace(
    ignoredirs=[sys.prefix, sys.exec_prefix],
    trace=0,
    count=1)

# run the new command using the given tracer
tracer.run('main()')

# make a report, placing output in the current directory
r = tracer.results()
r.write_results(show_missing=True, coverdir=".")
```