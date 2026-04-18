# Iterator Protocol[Â¶](#iterator-protocol "Link to this heading")

There are two functions specifically for working with iterators.

int PyIter\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyIter_Check "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

    Return non-zero if the object *o* can be safely passed to
    [`PyIter_NextItem()`](#c.PyIter_NextItem "PyIter_NextItem") and `0` otherwise.
    This function always succeeds.

int PyAIter\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyAIter_Check "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Return non-zero if the object *o* provides the `AsyncIterator`
    protocol, and `0` otherwise. This function always succeeds.

    Added in version 3.10.

int PyIter\_NextItem([PyObject](structures.html#c.PyObject "PyObject") \*iter, [PyObject](structures.html#c.PyObject "PyObject") \*\*item)[Â¶](#c.PyIter_NextItem "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Return `1` and set *item* to a [strong reference](../glossary.html#term-strong-reference) of the
    next value of the iterator *iter* on success.
    Return `0` and set *item* to `NULL` if there are no remaining values.
    Return `-1`, set *item* to `NULL` and set an exception on error.

    Added in version 3.14.

[PyObject](structures.html#c.PyObject "PyObject") \*PyIter\_Next([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyIter_Next "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    This is an older version of `PyIter_NextItem()`,
    which is retained for backwards compatibility.
    Prefer [`PyIter_NextItem()`](#c.PyIter_NextItem "PyIter_NextItem").

    Return the next value from the iterator *o*. The object must be an iterator
    according to [`PyIter_Check()`](#c.PyIter_Check "PyIter_Check") (it is up to the caller to check this).
    If there are no remaining values, returns `NULL` with no exception set.
    If an error occurs while retrieving the item, returns `NULL` and passes
    along the exception.

type PySendResult[Â¶](#c.PySendResult "Link to this definition")
:   The enum value used to represent different results of [`PyIter_Send()`](#c.PyIter_Send "PyIter_Send").

    Added in version 3.10.

[PySendResult](#c.PySendResult "PySendResult") PyIter\_Send([PyObject](structures.html#c.PyObject "PyObject") \*iter, [PyObject](structures.html#c.PyObject "PyObject") \*arg, [PyObject](structures.html#c.PyObject "PyObject") \*\*presult)[Â¶](#c.PyIter_Send "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Sends the *arg* value into the iterator *iter*. Returns:

    * `PYGEN_RETURN` if iterator returns. Return value is returned via *presult*.
    * `PYGEN_NEXT` if iterator yields. Yielded value is returned via *presult*.
    * `PYGEN_ERROR` if iterator has raised and exception. *presult* is set to `NULL`.

    Added in version 3.10.