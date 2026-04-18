# PyHash API[Â¶](#pyhash-api "Link to this heading")

See also the [`PyTypeObject.tp_hash`](typeobj.html#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash") member and [Hashing of numeric types](../library/stdtypes.html#numeric-hash).

type Py\_hash\_t[Â¶](#c.Py_hash_t "Link to this definition")
:   Hash value type: signed integer.

    Added in version 3.2.

type Py\_uhash\_t[Â¶](#c.Py_uhash_t "Link to this definition")
:   Hash value type: unsigned integer.

    Added in version 3.2.

Py\_HASH\_ALGORITHM[Â¶](#c.Py_HASH_ALGORITHM "Link to this definition")
:   A numerical value indicating the algorithm for hashing of [`str`](../library/stdtypes.html#str "str"),
    [`bytes`](../library/stdtypes.html#bytes "bytes"), and [`memoryview`](../library/stdtypes.html#memoryview "memoryview").

    The algorithm name is exposed by [`sys.hash_info.algorithm`](../library/sys.html#sys.hash_info.algorithm "sys.hash_info.algorithm").

    Added in version 3.4.

Py\_HASH\_FNV[Â¶](#c.Py_HASH_FNV "Link to this definition")

Py\_HASH\_SIPHASH24[Â¶](#c.Py_HASH_SIPHASH24 "Link to this definition")

Py\_HASH\_SIPHASH13[Â¶](#c.Py_HASH_SIPHASH13 "Link to this definition")
:   Numerical values to compare to [`Py_HASH_ALGORITHM`](#c.Py_HASH_ALGORITHM "Py_HASH_ALGORITHM") to determine
    which algorithm is used for hashing. The hash algorithm can be configured
    via the configure [`--with-hash-algorithm`](../using/configure.html#cmdoption-with-hash-algorithm) option.

    Added in version 3.4: Add `Py_HASH_FNV` and `Py_HASH_SIPHASH24`.

    Added in version 3.11: Add `Py_HASH_SIPHASH13`.

Py\_HASH\_CUTOFF[Â¶](#c.Py_HASH_CUTOFF "Link to this definition")
:   Buffers of length in range `[1, Py_HASH_CUTOFF)` are hashed using DJBX33A
    instead of the algorithm described by [`Py_HASH_ALGORITHM`](#c.Py_HASH_ALGORITHM "Py_HASH_ALGORITHM").

    * A `Py_HASH_CUTOFF` of 0 disables the optimization.
    * `Py_HASH_CUTOFF` must be non-negative and less or equal than 7.

    32-bit platforms should use a cutoff smaller than 64-bit platforms because
    it is easier to create colliding strings. A cutoff of 7 on 64-bit platforms
    and 5 on 32-bit platforms should provide a decent safety margin.

    This corresponds to the [`sys.hash_info.cutoff`](../library/sys.html#sys.hash_info.cutoff "sys.hash_info.cutoff") constant.

    Added in version 3.4.

PyHASH\_MODULUS[Â¶](#c.PyHASH_MODULUS "Link to this definition")
:   The [Mersenne prime](https://en.wikipedia.org/wiki/Mersenne_prime) `P = 2**n -1`,
    used for numeric hash scheme.

    This corresponds to the [`sys.hash_info.modulus`](../library/sys.html#sys.hash_info.modulus "sys.hash_info.modulus") constant.

    Added in version 3.13.

PyHASH\_BITS[Â¶](#c.PyHASH_BITS "Link to this definition")
:   The exponent `n` of `P` in [`PyHASH_MODULUS`](#c.PyHASH_MODULUS "PyHASH_MODULUS").

    Added in version 3.13.

PyHASH\_MULTIPLIER[Â¶](#c.PyHASH_MULTIPLIER "Link to this definition")
:   Prime multiplier used in string and various other hashes.

    Added in version 3.13.

PyHASH\_INF[Â¶](#c.PyHASH_INF "Link to this definition")
:   The hash value returned for a positive infinity.

    This corresponds to the [`sys.hash_info.inf`](../library/sys.html#sys.hash_info.inf "sys.hash_info.inf") constant.

    Added in version 3.13.

PyHASH\_IMAG[Â¶](#c.PyHASH_IMAG "Link to this definition")
:   The multiplier used for the imaginary part of a complex number.

    This corresponds to the [`sys.hash_info.imag`](../library/sys.html#sys.hash_info.imag "sys.hash_info.imag") constant.

    Added in version 3.13.

type PyHash\_FuncDef[Â¶](#c.PyHash_FuncDef "Link to this definition")
:   Hash function definition used by [`PyHash_GetFuncDef()`](#c.PyHash_GetFuncDef "PyHash_GetFuncDef").

    [Py\_hash\_t](#c.Py_hash_t "Py_hash_t") (\*const hash)(const void\*, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t"))[Â¶](#c.PyHash_FuncDef.hash "Link to this definition")
    :   Hash function.

    const char \*name[Â¶](#c.PyHash_FuncDef.name "Link to this definition")
    :   Hash function name (UTF-8 encoded string).

        This corresponds to the [`sys.hash_info.algorithm`](../library/sys.html#sys.hash_info.algorithm "sys.hash_info.algorithm") constant.

    const int hash\_bits[Â¶](#c.PyHash_FuncDef.hash_bits "Link to this definition")
    :   Internal size of the hash value in bits.

        This corresponds to the [`sys.hash_info.hash_bits`](../library/sys.html#sys.hash_info.hash_bits "sys.hash_info.hash_bits") constant.

    const int seed\_bits[Â¶](#c.PyHash_FuncDef.seed_bits "Link to this definition")
    :   Size of seed input in bits.

        This corresponds to the [`sys.hash_info.seed_bits`](../library/sys.html#sys.hash_info.seed_bits "sys.hash_info.seed_bits") constant.

    Added in version 3.4.

[PyHash\_FuncDef](#c.PyHash_FuncDef "PyHash_FuncDef") \*PyHash\_GetFuncDef(void)[Â¶](#c.PyHash_GetFuncDef "Link to this definition")
:   Get the hash function definition.

    See also

    [**PEP 456**](https://peps.python.org/pep-0456/) âSecure and interchangeable hash algorithmâ.

    Added in version 3.4.

[Py\_hash\_t](#c.Py_hash_t "Py_hash_t") Py\_HashPointer(const void \*ptr)[Â¶](#c.Py_HashPointer "Link to this definition")
:   Hash a pointer value: process the pointer value as an integer (cast it to
    `uintptr_t` internally). The pointer is not dereferenced.

    The function cannot fail: it cannot return `-1`.

    Added in version 3.13.

[Py\_hash\_t](#c.Py_hash_t "Py_hash_t") Py\_HashBuffer(const void \*ptr, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len)[Â¶](#c.Py_HashBuffer "Link to this definition")
:   Compute and return the hash value of a buffer of *len* bytes
    starting at address *ptr*. The hash is guaranteed to match that of
    [`bytes`](../library/stdtypes.html#bytes "bytes"), [`memoryview`](../library/stdtypes.html#memoryview "memoryview"), and other built-in objects
    that implement the [buffer protocol](buffer.html#bufferobjects).

    Use this function to implement hashing for immutable objects whose
    [`tp_richcompare`](typeobj.html#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare") function compares to another
    objectâs buffer.

    *len* must be greater than or equal to `0`.

    This function always succeeds.

    Added in version 3.14.

[Py\_hash\_t](#c.Py_hash_t "Py_hash_t") PyObject\_GenericHash([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyObject_GenericHash "Link to this definition")
:   Generic hashing function that is meant to be put into a type
    objectâs `tp_hash` slot.
    Its result only depends on the objectâs identity.

    **CPython implementation detail:** In CPython, it is equivalent to [`Py_HashPointer()`](#c.Py_HashPointer "Py_HashPointer").

    Added in version 3.13.