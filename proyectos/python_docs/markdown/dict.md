# Dictionary Objects[Â¶](#dictionary-objects "Link to this heading")

type PyDictObject[Â¶](#c.PyDictObject "Link to this definition")
:   This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") represents a Python dictionary object.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDict\_Type[Â¶](#c.PyDict_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python dictionary
    type. This is the same object as [`dict`](../library/stdtypes.html#dict "dict") in the Python layer.

int PyDict\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Check "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return true if *p* is a dict object or an instance of a subtype of the dict
    type. This function always succeeds.

int PyDict\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_CheckExact "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return true if *p* is a dict object, but not an instance of a subtype of
    the dict type. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_New()[Â¶](#c.PyDict_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new empty dictionary, or `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDictProxy\_New([PyObject](structures.html#c.PyObject "PyObject") \*mapping)[Â¶](#c.PyDictProxy_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a [`types.MappingProxyType`](../library/types.html#types.MappingProxyType "types.MappingProxyType") object for a mapping which
    enforces read-only behavior. This is normally used to create a view to
    prevent modification of the dictionary for non-dynamic class types.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictProxy\_Type[Â¶](#c.PyDictProxy_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for mapping proxy objects created by
    [`PyDictProxy_New()`](#c.PyDictProxy_New "PyDictProxy_New") and for the read-only `__dict__` attribute
    of many built-in types. A [`PyDictProxy_Type`](#c.PyDictProxy_Type "PyDictProxy_Type") instance provides a
    dynamic, read-only view of an underlying dictionary: changes to the
    underlying dictionary are reflected in the proxy, but the proxy itself
    does not support mutation operations. This corresponds to
    [`types.MappingProxyType`](../library/types.html#types.MappingProxyType "types.MappingProxyType") in Python.

void PyDict\_Clear([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Clear "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Empty an existing dictionary of all key-value pairs.

int PyDict\_Contains([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PyDict_Contains "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Determine if dictionary *p* contains *key*. If an item in *p* matches
    *key*, return `1`, otherwise return `0`. On error, return `-1`.
    This is equivalent to the Python expression `key in p`.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

int PyDict\_ContainsString([PyObject](structures.html#c.PyObject "PyObject") \*p, const char \*key)[Â¶](#c.PyDict_ContainsString "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    This is the same as [`PyDict_Contains()`](#c.PyDict_Contains "PyDict_Contains"), but *key* is specified as a
    const char\* UTF-8 encoded bytes string, rather than a
    [PyObject](structures.html#c.PyObject "PyObject")\*.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_Copy([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Copy "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new dictionary that contains the same key-value pairs as *p*.

int PyDict\_SetItem([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*val)[Â¶](#c.PyDict_SetItem "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Insert *val* into the dictionary *p* with a key of *key*. *key* must be
    [hashable](../glossary.html#term-hashable); if it isnât, [`TypeError`](../library/exceptions.html#TypeError "TypeError") will be raised. Return
    `0` on success or `-1` on failure. This function *does not* steal a
    reference to *val*.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

int PyDict\_SetItemString([PyObject](structures.html#c.PyObject "PyObject") \*p, const char \*key, [PyObject](structures.html#c.PyObject "PyObject") \*val)[Â¶](#c.PyDict_SetItemString "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    This is the same as [`PyDict_SetItem()`](#c.PyDict_SetItem "PyDict_SetItem"), but *key* is
    specified as a const char\* UTF-8 encoded bytes string,
    rather than a [PyObject](structures.html#c.PyObject "PyObject")\*.

int PyDict\_DelItem([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PyDict_DelItem "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Remove the entry in dictionary *p* with key *key*. *key* must be [hashable](../glossary.html#term-hashable);
    if it isnât, [`TypeError`](../library/exceptions.html#TypeError "TypeError") is raised.
    If *key* is not in the dictionary, [`KeyError`](../library/exceptions.html#KeyError "KeyError") is raised.
    Return `0` on success or `-1` on failure.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

int PyDict\_DelItemString([PyObject](structures.html#c.PyObject "PyObject") \*p, const char \*key)[Â¶](#c.PyDict_DelItemString "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    This is the same as [`PyDict_DelItem()`](#c.PyDict_DelItem "PyDict_DelItem"), but *key* is
    specified as a const char\* UTF-8 encoded bytes string,
    rather than a [PyObject](structures.html#c.PyObject "PyObject")\*.

int PyDict\_GetItemRef([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*\*result)[Â¶](#c.PyDict_GetItemRef "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return a new [strong reference](../glossary.html#term-strong-reference) to the object from dictionary *p*
    which has a key *key*:

    * If the key is present, set *\*result* to a new [strong reference](../glossary.html#term-strong-reference)
      to the value and return `1`.
    * If the key is missing, set *\*result* to `NULL` and return `0`.
    * On error, raise an exception and return `-1`.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

    Added in version 3.13.

    See also the [`PyObject_GetItem()`](object.html#c.PyObject_GetItem "PyObject_GetItem") function.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_GetItem([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PyDict_GetItem "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Return a [borrowed reference](../glossary.html#term-borrowed-reference) to the object from dictionary *p* which
    has a key *key*. Return `NULL` if the key *key* is missing *without*
    setting an exception.

    Note

    Exceptions that occur while this calls [`__hash__()`](../reference/datamodel.html#object.__hash__ "object.__hash__") and
    [`__eq__()`](../reference/datamodel.html#object.__eq__ "object.__eq__") methods are silently ignored.
    Prefer the [`PyDict_GetItemWithError()`](#c.PyDict_GetItemWithError "PyDict_GetItemWithError") function instead.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the returned
    [borrowed reference](../glossary.html#term-borrowed-reference) may become invalid if another thread modifies
    the dictionary concurrently. Prefer [`PyDict_GetItemRef()`](#c.PyDict_GetItemRef "PyDict_GetItemRef"), which
    returns a [strong reference](../glossary.html#term-strong-reference).

    Changed in version 3.10: Calling this API without an [attached thread state](../glossary.html#term-attached-thread-state) had been allowed for historical
    reason. It is no longer allowed.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_GetItemWithError([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PyDict_GetItemWithError "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Variant of [`PyDict_GetItem()`](#c.PyDict_GetItem "PyDict_GetItem") that does not suppress
    exceptions. Return `NULL` **with** an exception set if an exception
    occurred. Return `NULL` **without** an exception set if the key
    wasnât present.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the returned
    [borrowed reference](../glossary.html#term-borrowed-reference) may become invalid if another thread modifies
    the dictionary concurrently. Prefer [`PyDict_GetItemRef()`](#c.PyDict_GetItemRef "PyDict_GetItemRef"), which
    returns a [strong reference](../glossary.html#term-strong-reference).

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_GetItemString([PyObject](structures.html#c.PyObject "PyObject") \*p, const char \*key)[Â¶](#c.PyDict_GetItemString "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    This is the same as [`PyDict_GetItem()`](#c.PyDict_GetItem "PyDict_GetItem"), but *key* is specified as a
    const char\* UTF-8 encoded bytes string, rather than a
    [PyObject](structures.html#c.PyObject "PyObject")\*.

    Note

    Exceptions that occur while this calls [`__hash__()`](../reference/datamodel.html#object.__hash__ "object.__hash__") and
    [`__eq__()`](../reference/datamodel.html#object.__eq__ "object.__eq__") methods or while creating the temporary [`str`](../library/stdtypes.html#str "str")
    object are silently ignored.
    Prefer using the [`PyDict_GetItemWithError()`](#c.PyDict_GetItemWithError "PyDict_GetItemWithError") function with your own
    [`PyUnicode_FromString()`](unicode.html#c.PyUnicode_FromString "PyUnicode_FromString") *key* instead.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the returned
    [borrowed reference](../glossary.html#term-borrowed-reference) may become invalid if another thread modifies
    the dictionary concurrently. Prefer [`PyDict_GetItemStringRef()`](#c.PyDict_GetItemStringRef "PyDict_GetItemStringRef"),
    which returns a [strong reference](../glossary.html#term-strong-reference).

int PyDict\_GetItemStringRef([PyObject](structures.html#c.PyObject "PyObject") \*p, const char \*key, [PyObject](structures.html#c.PyObject "PyObject") \*\*result)[Â¶](#c.PyDict_GetItemStringRef "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Similar to [`PyDict_GetItemRef()`](#c.PyDict_GetItemRef "PyDict_GetItemRef"), but *key* is specified as a
    const char\* UTF-8 encoded bytes string, rather than a
    [PyObject](structures.html#c.PyObject "PyObject")\*.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_SetDefault([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*defaultobj)[Â¶](#c.PyDict_SetDefault "Link to this definition")
:   *Return value: Borrowed reference.* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    This is the same as the Python-level [`dict.setdefault()`](../library/stdtypes.html#dict.setdefault "dict.setdefault"). If present, it
    returns the value corresponding to *key* from the dictionary *p*. If the key
    is not in the dict, it is inserted with value *defaultobj* and *defaultobj*
    is returned. This function evaluates the hash function of *key* only once,
    instead of evaluating it independently for the lookup and the insertion.

    Added in version 3.4.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the returned
    [borrowed reference](../glossary.html#term-borrowed-reference) may become invalid if another thread modifies
    the dictionary concurrently. Prefer [`PyDict_SetDefaultRef()`](#c.PyDict_SetDefaultRef "PyDict_SetDefaultRef"),
    which returns a [strong reference](../glossary.html#term-strong-reference).

int PyDict\_SetDefaultRef([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*default\_value, [PyObject](structures.html#c.PyObject "PyObject") \*\*result)[Â¶](#c.PyDict_SetDefaultRef "Link to this definition")
:   *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Inserts *default\_value* into the dictionary *p* with a key of *key* if the
    key is not already present in the dictionary. If *result* is not `NULL`,
    then *\*result* is set to a [strong reference](../glossary.html#term-strong-reference) to either
    *default\_value*, if the key was not present, or the existing value, if *key*
    was already present in the dictionary.
    Returns `1` if the key was present and *default\_value* was not inserted,
    or `0` if the key was not present and *default\_value* was inserted.
    On failure, returns `-1`, sets an exception, and sets `*result`
    to `NULL`.

    For clarity: if you have a strong reference to *default\_value* before
    calling this function, then after it returns, you hold a strong reference
    to both *default\_value* and *\*result* (if itâs not `NULL`).
    These may refer to the same object: in that case you hold two separate
    references to it.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

    Added in version 3.13.

int PyDict\_Pop([PyObject](structures.html#c.PyObject "PyObject") \*p, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*\*result)[Â¶](#c.PyDict_Pop "Link to this definition")
:   *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Remove *key* from dictionary *p* and optionally return the removed value.
    Do not raise [`KeyError`](../library/exceptions.html#KeyError "KeyError") if the key is missing.

    * If the key is present, set *\*result* to a new reference to the removed
      value if *result* is not `NULL`, and return `1`.
    * If the key is missing, set *\*result* to `NULL` if *result* is not
      `NULL`, and return `0`.
    * On error, raise an exception and return `-1`.

    Similar to [`dict.pop()`](../library/stdtypes.html#dict.pop "dict.pop"), but without the default value and
    not raising [`KeyError`](../library/exceptions.html#KeyError "KeyError") if the key is missing.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

    Added in version 3.13.

int PyDict\_PopString([PyObject](structures.html#c.PyObject "PyObject") \*p, const char \*key, [PyObject](structures.html#c.PyObject "PyObject") \*\*result)[Â¶](#c.PyDict_PopString "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Similar to [`PyDict_Pop()`](#c.PyDict_Pop "PyDict_Pop"), but *key* is specified as a
    const char\* UTF-8 encoded bytes string, rather than a
    [PyObject](structures.html#c.PyObject "PyObject")\*.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_Items([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Items "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a [`PyListObject`](list.html#c.PyListObject "PyListObject") containing all the items from the dictionary.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_Keys([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Keys "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a [`PyListObject`](list.html#c.PyListObject "PyListObject") containing all the keys from the dictionary.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDict\_Values([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Values "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a [`PyListObject`](list.html#c.PyListObject "PyListObject") containing all the values from the dictionary
    *p*.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyDict\_Size([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_Size "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return the number of items in the dictionary. This is equivalent to
    `len(p)` on a dictionary.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyDict\_GET\_SIZE([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyDict_GET_SIZE "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Similar to [`PyDict_Size()`](#c.PyDict_Size "PyDict_Size"), but without error checking.

int PyDict\_Next([PyObject](structures.html#c.PyObject "PyObject") \*p, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*ppos, [PyObject](structures.html#c.PyObject "PyObject") \*\*pkey, [PyObject](structures.html#c.PyObject "PyObject") \*\*pvalue)[Â¶](#c.PyDict_Next "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Iterate over all key-value pairs in the dictionary *p*. The
    [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") referred to by *ppos* must be initialized to `0`
    prior to the first call to this function to start the iteration; the
    function returns true for each pair in the dictionary, and false once all
    pairs have been reported. The parameters *pkey* and *pvalue* should either
    point to [PyObject](structures.html#c.PyObject "PyObject")\* variables that will be filled in with each key
    and value, respectively, or may be `NULL`. Any references returned through
    them are borrowed. *ppos* should not be altered during iteration. Its
    value represents offsets within the internal dictionary structure, and
    since the structure is sparse, the offsets are not consecutive.

    For example:

    ```
    PyObject *key, *value;
    Py_ssize_t pos = 0;

    while (PyDict_Next(self->dict, &pos, &key, &value)) {
        /* do something interesting with the values... */
        ...
    }
    ```

    The dictionary *p* should not be mutated during iteration. It is safe to
    modify the values of the keys as you iterate over the dictionary, but only
    so long as the set of keys does not change. For example:

    ```
    PyObject *key, *value;
    Py_ssize_t pos = 0;

    while (PyDict_Next(self->dict, &pos, &key, &value)) {
        long i = PyLong_AsLong(value);
        if (i == -1 && PyErr_Occurred()) {
            return -1;
        }
        PyObject *o = PyLong_FromLong(i + 1);
        if (o == NULL)
            return -1;
        if (PyDict_SetItem(self->dict, key, o) < 0) {
            Py_DECREF(o);
            return -1;
        }
        Py_DECREF(o);
    }
    ```

    The function is not thread-safe in the [free-threaded](../glossary.html#term-free-threading)
    build without external synchronization. You can use
    [`Py_BEGIN_CRITICAL_SECTION`](synchronization.html#c.Py_BEGIN_CRITICAL_SECTION "Py_BEGIN_CRITICAL_SECTION") to lock the dictionary while iterating
    over it:

    ```
    Py_BEGIN_CRITICAL_SECTION(self->dict);
    while (PyDict_Next(self->dict, &pos, &key, &value)) {
        ...
    }
    Py_END_CRITICAL_SECTION();
    ```

    Note

    On the free-threaded build, this function can be used safely inside a
    critical section. However, the references returned for *pkey* and *pvalue*
    are [borrowed](../glossary.html#term-borrowed-reference) and are only valid while the
    critical section is held. If you need to use these objects outside the
    critical section or when the critical section can be suspended, create a
    [strong reference](../glossary.html#term-strong-reference) (for example, using
    [`Py_NewRef()`](refcounting.html#c.Py_NewRef "Py_NewRef")).

int PyDict\_Merge([PyObject](structures.html#c.PyObject "PyObject") \*a, [PyObject](structures.html#c.PyObject "PyObject") \*b, int override)[Â¶](#c.PyDict_Merge "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Iterate over mapping object *b* adding key-value pairs to dictionary *a*.
    *b* may be a dictionary, or any object supporting [`PyMapping_Keys()`](mapping.html#c.PyMapping_Keys "PyMapping_Keys")
    and [`PyObject_GetItem()`](object.html#c.PyObject_GetItem "PyObject_GetItem"). If *override* is true, existing pairs in *a*
    will be replaced if a matching key is found in *b*, otherwise pairs will
    only be added if there is not a matching key in *a*. Return `0` on
    success or `-1` if an exception was raised.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), when *b* is a
    [`dict`](../library/stdtypes.html#dict "dict") (with the standard iterator), both *a* and *b* are locked
    for the duration of the operation. When *b* is a non-dict mapping, only
    *a* is locked; *b* may be concurrently modified by another thread.

int PyDict\_Update([PyObject](structures.html#c.PyObject "PyObject") \*a, [PyObject](structures.html#c.PyObject "PyObject") \*b)[Â¶](#c.PyDict_Update "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    This is the same as `PyDict_Merge(a, b, 1)` in C, and is similar to
    `a.update(b)` in Python except that [`PyDict_Update()`](#c.PyDict_Update "PyDict_Update") doesnât fall
    back to the iterating over a sequence of key value pairs if the second
    argument has no âkeysâ attribute. Return `0` on success or `-1` if an
    exception was raised.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), when *b* is a
    [`dict`](../library/stdtypes.html#dict "dict") (with the standard iterator), both *a* and *b* are locked
    for the duration of the operation. When *b* is a non-dict mapping, only
    *a* is locked; *b* may be concurrently modified by another thread.

int PyDict\_MergeFromSeq2([PyObject](structures.html#c.PyObject "PyObject") \*a, [PyObject](structures.html#c.PyObject "PyObject") \*seq2, int override)[Â¶](#c.PyDict_MergeFromSeq2 "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Update or merge into dictionary *a*, from the key-value pairs in *seq2*.
    *seq2* must be an iterable object producing iterable objects of length 2,
    viewed as key-value pairs. In case of duplicate keys, the last wins if
    *override* is true, else the first wins. Return `0` on success or `-1`
    if an exception was raised. Equivalent Python (except for the return
    value):

    ```
    def PyDict_MergeFromSeq2(a, seq2, override):
        for key, value in seq2:
            if override or key not in a:
                a[key] = value
    ```

    Note

    In the [free-threaded](../glossary.html#term-free-threading) build, only *a* is locked.
    The iteration over *seq2* is not synchronized; *seq2* may be concurrently
    modified by another thread.

int PyDict\_AddWatcher([PyDict\_WatchCallback](#c.PyDict_WatchCallback "PyDict_WatchCallback") callback)[Â¶](#c.PyDict_AddWatcher "Link to this definition")
:   *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Register *callback* as a dictionary watcher. Return a non-negative integer
    id which must be passed to future calls to [`PyDict_Watch()`](#c.PyDict_Watch "PyDict_Watch"). In case
    of error (e.g. no more watcher IDs available), return `-1` and set an
    exception.

    Note

    This function is not internally synchronized. In the
    [free-threaded](../glossary.html#term-free-threading) build, callers should ensure no
    concurrent calls to [`PyDict_AddWatcher()`](#c.PyDict_AddWatcher "PyDict_AddWatcher") or
    [`PyDict_ClearWatcher()`](#c.PyDict_ClearWatcher "PyDict_ClearWatcher") are in progress.

    Added in version 3.12.

int PyDict\_ClearWatcher(int watcher\_id)[Â¶](#c.PyDict_ClearWatcher "Link to this definition")
:   *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Clear watcher identified by *watcher\_id* previously returned from
    [`PyDict_AddWatcher()`](#c.PyDict_AddWatcher "PyDict_AddWatcher"). Return `0` on success, `-1` on error (e.g.
    if the given *watcher\_id* was never registered.)

    Note

    This function is not internally synchronized. In the
    [free-threaded](../glossary.html#term-free-threading) build, callers should ensure no
    concurrent calls to [`PyDict_AddWatcher()`](#c.PyDict_AddWatcher "PyDict_AddWatcher") or
    [`PyDict_ClearWatcher()`](#c.PyDict_ClearWatcher "PyDict_ClearWatcher") are in progress.

    Added in version 3.12.

int PyDict\_Watch(int watcher\_id, [PyObject](structures.html#c.PyObject "PyObject") \*dict)[Â¶](#c.PyDict_Watch "Link to this definition")
:   *Thread safety: [Safe to call without external synchronization on distinct objects](../library/threadsafety.html#threadsafety-level-distinct).*

    Mark dictionary *dict* as watched. The callback granted *watcher\_id* by
    [`PyDict_AddWatcher()`](#c.PyDict_AddWatcher "PyDict_AddWatcher") will be called when *dict* is modified or
    deallocated. Return `0` on success or `-1` on error.

    Added in version 3.12.

int PyDict\_Unwatch(int watcher\_id, [PyObject](structures.html#c.PyObject "PyObject") \*dict)[Â¶](#c.PyDict_Unwatch "Link to this definition")
:   *Thread safety: [Safe to call without external synchronization on distinct objects](../library/threadsafety.html#threadsafety-level-distinct).*

    Mark dictionary *dict* as no longer watched. The callback granted
    *watcher\_id* by [`PyDict_AddWatcher()`](#c.PyDict_AddWatcher "PyDict_AddWatcher") will no longer be called when
    *dict* is modified or deallocated. The dict must previously have been
    watched by this watcher. Return `0` on success or `-1` on error.

    Added in version 3.12.

type PyDict\_WatchEvent[Â¶](#c.PyDict_WatchEvent "Link to this definition")
:   Enumeration of possible dictionary watcher events: `PyDict_EVENT_ADDED`,
    `PyDict_EVENT_MODIFIED`, `PyDict_EVENT_DELETED`, `PyDict_EVENT_CLONED`,
    `PyDict_EVENT_CLEARED`, or `PyDict_EVENT_DEALLOCATED`.

    Added in version 3.12.

typedef int (\*PyDict\_WatchCallback)([PyDict\_WatchEvent](#c.PyDict_WatchEvent "PyDict_WatchEvent") event, [PyObject](structures.html#c.PyObject "PyObject") \*dict, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*new\_value)[Â¶](#c.PyDict_WatchCallback "Link to this definition")
:   Type of a dict watcher callback function.

    If *event* is `PyDict_EVENT_CLEARED` or `PyDict_EVENT_DEALLOCATED`, both
    *key* and *new\_value* will be `NULL`. If *event* is `PyDict_EVENT_ADDED`
    or `PyDict_EVENT_MODIFIED`, *new\_value* will be the new value for *key*.
    If *event* is `PyDict_EVENT_DELETED`, *key* is being deleted from the
    dictionary and *new\_value* will be `NULL`.

    `PyDict_EVENT_CLONED` occurs when *dict* was previously empty and another
    dict is merged into it. To maintain efficiency of this operation, per-key
    `PyDict_EVENT_ADDED` events are not issued in this case; instead a
    single `PyDict_EVENT_CLONED` is issued, and *key* will be the source
    dictionary.

    The callback may inspect but must not modify *dict*; doing so could have
    unpredictable effects, including infinite recursion. Do not trigger Python
    code execution in the callback, as it could modify the dict as a side effect.

    If *event* is `PyDict_EVENT_DEALLOCATED`, taking a new reference in the
    callback to the about-to-be-destroyed dictionary will resurrect it and
    prevent it from being freed at this time. When the resurrected object is
    destroyed later, any watcher callbacks active at that time will be called
    again.

    Callbacks occur before the notified modification to *dict* takes place, so
    the prior state of *dict* can be inspected.

    If the callback sets an exception, it must return `-1`; this exception will
    be printed as an unraisable exception using [`PyErr_WriteUnraisable()`](exceptions.html#c.PyErr_WriteUnraisable "PyErr_WriteUnraisable").
    Otherwise it should return `0`.

    There may already be a pending exception set on entry to the callback. In
    this case, the callback should return `0` with the same exception still
    set. This means the callback may not call any other API that can set an
    exception unless it saves and clears the exception state first, and restores
    it before returning.

    Added in version 3.12.

## Dictionary View Objects[Â¶](#dictionary-view-objects "Link to this heading")

int PyDictViewSet\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyDictViewSet_Check "Link to this definition")
:   Return true if *op* is a view of a set inside a dictionary. This is currently
    equivalent to [PyDictKeys\_Check](#c.PyDictKeys_Check "PyDictKeys_Check")([op](#c.PyDictViewSet_Check "op")) || [PyDictItems\_Check](#c.PyDictItems_Check "PyDictItems_Check")(op). This
    function always succeeds.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictKeys\_Type[Â¶](#c.PyDictKeys_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Type object for a view of dictionary keys. In Python, this is the type of
    the object returned by [`dict.keys()`](../library/stdtypes.html#dict.keys "dict.keys").

int PyDictKeys\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyDictKeys_Check "Link to this definition")
:   Return true if *op* is an instance of a dictionary keys view. This function
    always succeeds.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictValues\_Type[Â¶](#c.PyDictValues_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Type object for a view of dictionary values. In Python, this is the type of
    the object returned by [`dict.values()`](../library/stdtypes.html#dict.values "dict.values").

int PyDictValues\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyDictValues_Check "Link to this definition")
:   Return true if *op* is an instance of a dictionary values view. This function
    always succeeds.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictItems\_Type[Â¶](#c.PyDictItems_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Type object for a view of dictionary items. In Python, this is the type of
    the object returned by [`dict.items()`](../library/stdtypes.html#dict.items "dict.items").

int PyDictItems\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyDictItems_Check "Link to this definition")
:   Return true if *op* is an instance of a dictionary items view. This function
    always succeeds.

## Ordered Dictionaries[Â¶](#ordered-dictionaries "Link to this heading")

Pythonâs C API provides interface for [`collections.OrderedDict`](../library/collections.html#collections.OrderedDict "collections.OrderedDict") from C.
Since Python 3.7, dictionaries are ordered by default, so there is usually
little need for these functions; prefer `PyDict*` where possible.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyODict\_Type[Â¶](#c.PyODict_Type "Link to this definition")
:   Type object for ordered dictionaries. This is the same object as
    [`collections.OrderedDict`](../library/collections.html#collections.OrderedDict "collections.OrderedDict") in the Python layer.

int PyODict\_Check([PyObject](structures.html#c.PyObject "PyObject") \*od)[Â¶](#c.PyODict_Check "Link to this definition")
:   Return true if *od* is an ordered dictionary object or an instance of a
    subtype of the [`OrderedDict`](../library/collections.html#collections.OrderedDict "collections.OrderedDict") type. This function
    always succeeds.

int PyODict\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*od)[Â¶](#c.PyODict_CheckExact "Link to this definition")
:   Return true if *od* is an ordered dictionary object, but not an instance of
    a subtype of the [`OrderedDict`](../library/collections.html#collections.OrderedDict "collections.OrderedDict") type.
    This function always succeeds.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyODictKeys\_Type[Â¶](#c.PyODictKeys_Type "Link to this definition")
:   Analogous to [`PyDictKeys_Type`](#c.PyDictKeys_Type "PyDictKeys_Type") for ordered dictionaries.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyODictValues\_Type[Â¶](#c.PyODictValues_Type "Link to this definition")
:   Analogous to [`PyDictValues_Type`](#c.PyDictValues_Type "PyDictValues_Type") for ordered dictionaries.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyODictItems\_Type[Â¶](#c.PyODictItems_Type "Link to this definition")
:   Analogous to [`PyDictItems_Type`](#c.PyDictItems_Type "PyDictItems_Type") for ordered dictionaries.

[PyObject](structures.html#c.PyObject "PyObject") \*PyODict\_New(void)[Â¶](#c.PyODict_New "Link to this definition")
:   Return a new empty ordered dictionary, or `NULL` on failure.

    This is analogous to [`PyDict_New()`](#c.PyDict_New "PyDict_New").

int PyODict\_SetItem([PyObject](structures.html#c.PyObject "PyObject") \*od, [PyObject](structures.html#c.PyObject "PyObject") \*key, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PyODict_SetItem "Link to this definition")
:   Insert *value* into the ordered dictionary *od* with a key of *key*.
    Return `0` on success or `-1` with an exception set on failure.

    This is analogous to [`PyDict_SetItem()`](#c.PyDict_SetItem "PyDict_SetItem").

int PyODict\_DelItem([PyObject](structures.html#c.PyObject "PyObject") \*od, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PyODict_DelItem "Link to this definition")
:   Remove the entry in the ordered dictionary *od* with key *key*.
    Return `0` on success or `-1` with an exception set on failure.

    This is analogous to [`PyDict_DelItem()`](#c.PyDict_DelItem "PyDict_DelItem").

These are [soft deprecated](../glossary.html#term-soft-deprecated) aliases to `PyDict` APIs:

| `PyODict` | `PyDict` |
| --- | --- |
| PyODict\_GetItem(od, key)[Â¶](#c.PyODict_GetItem "Link to this definition") | [`PyDict_GetItem()`](#c.PyDict_GetItem "PyDict_GetItem") |
| PyODict\_GetItemWithError(od, key)[Â¶](#c.PyODict_GetItemWithError "Link to this definition") | [`PyDict_GetItemWithError()`](#c.PyDict_GetItemWithError "PyDict_GetItemWithError") |
| PyODict\_GetItemString(od, key)[Â¶](#c.PyODict_GetItemString "Link to this definition") | [`PyDict_GetItemString()`](#c.PyDict_GetItemString "PyDict_GetItemString") |
| PyODict\_Contains(od, key)[Â¶](#c.PyODict_Contains "Link to this definition") | [`PyDict_Contains()`](#c.PyDict_Contains "PyDict_Contains") |
| PyODict\_Size(od)[Â¶](#c.PyODict_Size "Link to this definition") | [`PyDict_Size()`](#c.PyDict_Size "PyDict_Size") |
| PyODict\_SIZE(od)[Â¶](#c.PyODict_SIZE "Link to this definition") | [`PyDict_GET_SIZE()`](#c.PyDict_GET_SIZE "PyDict_GET_SIZE") |