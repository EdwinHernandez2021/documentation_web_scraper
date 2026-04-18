# `importlib.resources.abc` â Abstract base classes for resources[Â¶](#module-importlib.resources.abc "Link to this heading")

**Source code:** [Lib/importlib/resources/abc.py](https://github.com/python/cpython/tree/3.14/Lib/importlib/resources/abc.py)

---

Added in version 3.11.

*class* importlib.resources.abc.ResourceReader[Â¶](#importlib.resources.abc.ResourceReader "Link to this definition")
:   *Superseded by TraversableResources*

    An [abstract base class](../glossary.html#term-abstract-base-class) to provide the ability to read
    *resources*.

    From the perspective of this ABC, a *resource* is a binary
    artifact that is shipped within a package. Typically this is
    something like a data file that lives next to the `__init__.py`
    file of the package. The purpose of this class is to help abstract
    out the accessing of such data files so that it does not matter if
    the package and its data file(s) are stored e.g. in a zip file
    versus on the file system.

    For any of methods of this class, a *resource* argument is
    expected to be a [path-like object](../glossary.html#term-path-like-object) which represents
    conceptually just a file name. This means that no subdirectory
    paths should be included in the *resource* argument. This is
    because the location of the package the reader is for, acts as the
    âdirectoryâ. Hence the metaphor for directories and file
    names is packages and resources, respectively. This is also why
    instances of this class are expected to directly correlate to
    a specific package (instead of potentially representing multiple
    packages or a module).

    Loaders that wish to support resource reading are expected to
    provide a method called `get_resource_reader(fullname)` which
    returns an object implementing this ABCâs interface. If the module
    specified by fullname is not a package, this method should return
    [`None`](constants.html#None "None"). An object compatible with this ABC should only be
    returned when the specified module is a package.

    Deprecated since version 3.12: Use [`importlib.resources.abc.TraversableResources`](#importlib.resources.abc.TraversableResources "importlib.resources.abc.TraversableResources") instead.

    *abstractmethod* open\_resource(*resource*)[Â¶](#importlib.resources.abc.ResourceReader.open_resource "Link to this definition")
    :   Returns an opened, [file-like object](../glossary.html#term-file-like-object) for binary reading
        of the *resource*.

        If the resource cannot be found, [`FileNotFoundError`](exceptions.html#FileNotFoundError "FileNotFoundError") is
        raised.

    *abstractmethod* resource\_path(*resource*)[Â¶](#importlib.resources.abc.ResourceReader.resource_path "Link to this definition")
    :   Returns the file system path to the *resource*.

        If the resource does not concretely exist on the file system,
        raise [`FileNotFoundError`](exceptions.html#FileNotFoundError "FileNotFoundError").

    *abstractmethod* is\_resource(*path*)[Â¶](#importlib.resources.abc.ResourceReader.is_resource "Link to this definition")
    :   Returns `True` if the named *path* is considered a resource.
        [`FileNotFoundError`](exceptions.html#FileNotFoundError "FileNotFoundError") is raised if *path* does not exist.

        Changed in version 3.10: The argument *name* was renamed to *path*.

    *abstractmethod* contents()[Â¶](#importlib.resources.abc.ResourceReader.contents "Link to this definition")
    :   Returns an [iterable](../glossary.html#term-iterable) of strings over the contents of
        the package. Do note that it is not required that all names
        returned by the iterator be actual resources, e.g. it is
        acceptable to return names for which [`is_resource()`](#importlib.resources.abc.ResourceReader.is_resource "importlib.resources.abc.ResourceReader.is_resource") would
        be false.

        Allowing non-resource names to be returned is to allow for
        situations where how a package and its resources are stored
        are known a priori and the non-resource names would be useful.
        For instance, returning subdirectory names is allowed so that
        when it is known that the package and resources are stored on
        the file system then those subdirectory names can be used
        directly.

        The abstract method returns an iterable of no items.

*class* importlib.resources.abc.Traversable[Â¶](#importlib.resources.abc.Traversable "Link to this definition")
:   An object with a subset of [`pathlib.Path`](pathlib.html#pathlib.Path "pathlib.Path") methods suitable for
    traversing directories and opening files.

    For a representation of the object on the file-system, use
    [`importlib.resources.as_file()`](importlib.resources.html#importlib.resources.as_file "importlib.resources.as_file").

    name[Â¶](#importlib.resources.abc.Traversable.name "Link to this definition")
    :   Abstract. The base name of this object without any parent references.

    *abstractmethod* iterdir()[Â¶](#importlib.resources.abc.Traversable.iterdir "Link to this definition")
    :   Yield Traversable objects in self.

    *abstractmethod* is\_dir()[Â¶](#importlib.resources.abc.Traversable.is_dir "Link to this definition")
    :   Return `True` if self is a directory.

    *abstractmethod* is\_file()[Â¶](#importlib.resources.abc.Traversable.is_file "Link to this definition")
    :   Return `True` if self is a file.

    *abstractmethod* joinpath(*\*pathsegments*)[Â¶](#importlib.resources.abc.Traversable.joinpath "Link to this definition")
    :   Traverse directories according to *pathsegments* and return
        the result as `Traversable`.

        Each *pathsegments* argument may contain multiple names separated by
        forward slashes (`/`, `posixpath.sep` ).
        For example, the following are equivalent:

        ```
        files.joinpath('subdir', 'subsuddir', 'file.txt')
        files.joinpath('subdir/subsuddir/file.txt')
        ```

        Note that some `Traversable` implementations
        might not be updated to the latest version of the protocol.
        For compatibility with such implementations, provide a single argument
        without path separators to each call to `joinpath`. For example:

        ```
        files.joinpath('subdir').joinpath('subsubdir').joinpath('file.txt')
        ```

        Changed in version 3.11: `joinpath` accepts multiple *pathsegments*, and these segments
        may contain forward slashes as path separators.
        Previously, only a single *child* argument was accepted.

    *abstractmethod* \_\_truediv\_\_(*child*)[Â¶](#importlib.resources.abc.Traversable.__truediv__ "Link to this definition")
    :   Return Traversable child in self.
        Equivalent to `joinpath(child)`.

    *abstractmethod* open(*mode='r'*, *\*args*, *\*\*kwargs*)[Â¶](#importlib.resources.abc.Traversable.open "Link to this definition")
    :   *mode* may be ârâ or ârbâ to open as text or binary. Return a handle
        suitable for reading (same as [`pathlib.Path.open`](pathlib.html#pathlib.Path.open "pathlib.Path.open")).

        When opening as text, accepts encoding parameters such as those
        accepted by [`io.TextIOWrapper`](io.html#io.TextIOWrapper "io.TextIOWrapper").

    read\_bytes()[Â¶](#importlib.resources.abc.Traversable.read_bytes "Link to this definition")
    :   Read contents of self as bytes.

    read\_text(*encoding=None*)[Â¶](#importlib.resources.abc.Traversable.read_text "Link to this definition")
    :   Read contents of self as text.

*class* importlib.resources.abc.TraversableResources[Â¶](#importlib.resources.abc.TraversableResources "Link to this definition")
:   An abstract base class for resource readers capable of serving
    the [`importlib.resources.files()`](importlib.resources.html#importlib.resources.files "importlib.resources.files") interface. Subclasses
    [`ResourceReader`](#importlib.resources.abc.ResourceReader "importlib.resources.abc.ResourceReader") and provides
    concrete implementations of the `ResourceReader`âs
    abstract methods. Therefore, any loader supplying
    `TraversableResources` also supplies `ResourceReader`.

    Loaders that wish to support resource reading are expected to
    implement this interface.

    *abstractmethod* files()[Â¶](#importlib.resources.abc.TraversableResources.files "Link to this definition")
    :   Returns a [`importlib.resources.abc.Traversable`](#importlib.resources.abc.Traversable "importlib.resources.abc.Traversable") object for the loaded
        package.