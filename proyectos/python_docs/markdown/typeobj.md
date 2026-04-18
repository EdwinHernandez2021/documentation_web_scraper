# Type Object Structures[Â¶](#type-object-structures "Link to this heading")

Perhaps one of the most important structures of the Python object system is the
structure that defines a new type: the [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") structure. Type
objects can be handled using any of the `PyObject_*` or
`PyType_*` functions, but do not offer much thatâs interesting to most
Python applications. These objects are fundamental to how objects behave, so
they are very important to the interpreter itself and to any extension module
that implements new types.

Type objects are fairly large compared to most of the standard types. The reason
for the size is that each type object stores a large number of values, mostly C
function pointers, each of which implements a small part of the typeâs
functionality. The fields of the type object are examined in detail in this
section. The fields will be described in the order in which they occur in the
structure.

In addition to the following quick reference, the [Examples](#typedef-examples)
section provides at-a-glance insight into the meaning and use of
[`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject").

## Quick Reference[Â¶](#quick-reference "Link to this heading")

### âtp slotsâ[Â¶](#tp-slots "Link to this heading")

| PyTypeObject Slot [[1]](#slots) | [Type](#slot-typedefs-table) | special methods/attrs | Info [[2]](#cols) | | | |
| --- | --- | --- | --- | --- | --- | --- |
| O | T | D | I |
| <R> [`tp_name`](#c.PyTypeObject.tp_name "PyTypeObject.tp_name") | const char \* | \_\_name\_\_ | X | X |  |  |
| [`tp_basicsize`](#c.PyTypeObject.tp_basicsize "PyTypeObject.tp_basicsize") | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") |  | X | X |  | X |
| [`tp_itemsize`](#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize") | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") |  |  | X |  | X |
| [`tp_dealloc`](#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc") | [`destructor`](#c.destructor "destructor") |  | X | X |  | X |
| [`tp_vectorcall_offset`](#c.PyTypeObject.tp_vectorcall_offset "PyTypeObject.tp_vectorcall_offset") | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") |  |  | X |  | X |
| ([`tp_getattr`](#c.PyTypeObject.tp_getattr "PyTypeObject.tp_getattr")) | [`getattrfunc`](#c.getattrfunc "getattrfunc") | \_\_getattribute\_\_, \_\_getattr\_\_ |  |  |  | G |
| ([`tp_setattr`](#c.PyTypeObject.tp_setattr "PyTypeObject.tp_setattr")) | [`setattrfunc`](#c.setattrfunc "setattrfunc") | \_\_setattr\_\_, \_\_delattr\_\_ |  |  |  | G |
| [`tp_as_async`](#c.PyTypeObject.tp_as_async "PyTypeObject.tp_as_async") | [`PyAsyncMethods`](#c.PyAsyncMethods "PyAsyncMethods") \* | [sub-slots](#sub-slots) |  |  |  | % |
| [`tp_repr`](#c.PyTypeObject.tp_repr "PyTypeObject.tp_repr") | [`reprfunc`](#c.reprfunc "reprfunc") | \_\_repr\_\_ | X | X |  | X |
| [`tp_as_number`](#c.PyTypeObject.tp_as_number "PyTypeObject.tp_as_number") | [`PyNumberMethods`](#c.PyNumberMethods "PyNumberMethods") \* | [sub-slots](#sub-slots) |  |  |  | % |
| [`tp_as_sequence`](#c.PyTypeObject.tp_as_sequence "PyTypeObject.tp_as_sequence") | [`PySequenceMethods`](#c.PySequenceMethods "PySequenceMethods") \* | [sub-slots](#sub-slots) |  |  |  | % |
| [`tp_as_mapping`](#c.PyTypeObject.tp_as_mapping "PyTypeObject.tp_as_mapping") | [`PyMappingMethods`](#c.PyMappingMethods "PyMappingMethods") \* | [sub-slots](#sub-slots) |  |  |  | % |
| [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash") | [`hashfunc`](#c.hashfunc "hashfunc") | \_\_hash\_\_ | X |  |  | G |
| [`tp_call`](#c.PyTypeObject.tp_call "PyTypeObject.tp_call") | [`ternaryfunc`](#c.ternaryfunc "ternaryfunc") | \_\_call\_\_ |  | X |  | X |
| [`tp_str`](#c.PyTypeObject.tp_str "PyTypeObject.tp_str") | [`reprfunc`](#c.reprfunc "reprfunc") | \_\_str\_\_ | X |  |  | X |
| [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro") | [`getattrofunc`](#c.getattrofunc "getattrofunc") | \_\_getattribute\_\_, \_\_getattr\_\_ | X | X |  | G |
| [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro") | [`setattrofunc`](#c.setattrofunc "setattrofunc") | \_\_setattr\_\_, \_\_delattr\_\_ | X | X |  | G |
| [`tp_as_buffer`](#c.PyTypeObject.tp_as_buffer "PyTypeObject.tp_as_buffer") | [`PyBufferProcs`](#c.PyBufferProcs "PyBufferProcs") \* | [sub-slots](#sub-slots) |  |  |  | % |
| [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") | unsigned long |  | X | X |  | ? |
| [`tp_doc`](#c.PyTypeObject.tp_doc "PyTypeObject.tp_doc") | const char \* | \_\_doc\_\_ | X | X |  |  |
| [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") | [`traverseproc`](gcsupport.html#c.traverseproc "traverseproc") |  |  | X |  | G |
| [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") | [`inquiry`](gcsupport.html#c.inquiry "inquiry") |  |  | X |  | G |
| [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare") | [`richcmpfunc`](#c.richcmpfunc "richcmpfunc") | \_\_lt\_\_, \_\_le\_\_, \_\_eq\_\_, \_\_ne\_\_, \_\_gt\_\_, \_\_ge\_\_ | X |  |  | G |
| ([`tp_weaklistoffset`](#c.PyTypeObject.tp_weaklistoffset "PyTypeObject.tp_weaklistoffset")) | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") |  |  | X |  | ? |
| [`tp_iter`](#c.PyTypeObject.tp_iter "PyTypeObject.tp_iter") | [`getiterfunc`](#c.getiterfunc "getiterfunc") | \_\_iter\_\_ |  |  |  | X |
| [`tp_iternext`](#c.PyTypeObject.tp_iternext "PyTypeObject.tp_iternext") | [`iternextfunc`](#c.iternextfunc "iternextfunc") | \_\_next\_\_ |  |  |  | X |
| [`tp_methods`](#c.PyTypeObject.tp_methods "PyTypeObject.tp_methods") | [`PyMethodDef`](structures.html#c.PyMethodDef "PyMethodDef") [] |  | X | X |  |  |
| [`tp_members`](#c.PyTypeObject.tp_members "PyTypeObject.tp_members") | [`PyMemberDef`](structures.html#c.PyMemberDef "PyMemberDef") [] |  |  | X |  |  |
| [`tp_getset`](#c.PyTypeObject.tp_getset "PyTypeObject.tp_getset") | [`PyGetSetDef`](structures.html#c.PyGetSetDef "PyGetSetDef") [] |  | X | X |  |  |
| [`tp_base`](#c.PyTypeObject.tp_base "PyTypeObject.tp_base") | [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") \* | \_\_base\_\_ |  |  | X |  |
| [`tp_dict`](#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | \_\_dict\_\_ |  |  | ? |  |
| [`tp_descr_get`](#c.PyTypeObject.tp_descr_get "PyTypeObject.tp_descr_get") | [`descrgetfunc`](#c.descrgetfunc "descrgetfunc") | \_\_get\_\_ |  |  |  | X |
| [`tp_descr_set`](#c.PyTypeObject.tp_descr_set "PyTypeObject.tp_descr_set") | [`descrsetfunc`](#c.descrsetfunc "descrsetfunc") | \_\_set\_\_, \_\_delete\_\_ |  |  |  | X |
| ([`tp_dictoffset`](#c.PyTypeObject.tp_dictoffset "PyTypeObject.tp_dictoffset")) | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") |  |  | X |  | ? |
| [`tp_init`](#c.PyTypeObject.tp_init "PyTypeObject.tp_init") | [`initproc`](#c.initproc "initproc") | \_\_init\_\_ | X | X |  | X |
| [`tp_alloc`](#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") | [`allocfunc`](#c.allocfunc "allocfunc") |  | X |  | ? | ? |
| [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") | [`newfunc`](#c.newfunc "newfunc") | \_\_new\_\_ | X | X | ? | ? |
| [`tp_free`](#c.PyTypeObject.tp_free "PyTypeObject.tp_free") | [`freefunc`](#c.freefunc "freefunc") |  | X | X | ? | ? |
| [`tp_is_gc`](#c.PyTypeObject.tp_is_gc "PyTypeObject.tp_is_gc") | [`inquiry`](gcsupport.html#c.inquiry "inquiry") |  |  | X |  | X |
| <[`tp_bases`](#c.PyTypeObject.tp_bases "PyTypeObject.tp_bases")> | [`PyObject`](structures.html#c.PyObject "PyObject") \* | \_\_bases\_\_ |  |  | ~ |  |
| <[`tp_mro`](#c.PyTypeObject.tp_mro "PyTypeObject.tp_mro")> | [`PyObject`](structures.html#c.PyObject "PyObject") \* | \_\_mro\_\_ |  |  | ~ |  |
| [[`tp_cache`](#c.PyTypeObject.tp_cache "PyTypeObject.tp_cache")] | [`PyObject`](structures.html#c.PyObject "PyObject") \* |  |  |  |  | |
| [[`tp_subclasses`](#c.PyTypeObject.tp_subclasses "PyTypeObject.tp_subclasses")] | void \* | \_\_subclasses\_\_ |  |  |  | |
| [[`tp_weaklist`](#c.PyTypeObject.tp_weaklist "PyTypeObject.tp_weaklist")] | [`PyObject`](structures.html#c.PyObject "PyObject") \* |  |  |  |  | |
| ([`tp_del`](#c.PyTypeObject.tp_del "PyTypeObject.tp_del")) | [`destructor`](#c.destructor "destructor") |  |  |  |  |  |
| [[`tp_version_tag`](#c.PyTypeObject.tp_version_tag "PyTypeObject.tp_version_tag")] | unsigned int |  |  |  |  | |
| [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") | [`destructor`](#c.destructor "destructor") | \_\_del\_\_ |  |  |  | X |
| [`tp_vectorcall`](#c.PyTypeObject.tp_vectorcall "PyTypeObject.tp_vectorcall") | [`vectorcallfunc`](call.html#c.vectorcallfunc "vectorcallfunc") |  |  |  |  |  |
| [[`tp_watched`](#c.PyTypeObject.tp_watched "PyTypeObject.tp_watched")] | unsigned char |  |  |  |  |  |

[[1](#id1)]

**()**: A slot name in parentheses indicates it is (effectively) deprecated.

**<>**: Names in angle brackets should be initially set to `NULL` and
treated as read-only.

**[]**: Names in square brackets are for internal use only.

**<R>** (as a prefix) means the field is required (must be non-`NULL`).


[[2](#id2)]

Columns:

**âOâ**: set on [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type")

**âTâ**: set on [`PyType_Type`](type.html#c.PyType_Type "PyType_Type")

**âDâ**: default (if slot is set to `NULL`)

```
X - PyType_Ready sets this value if it is NULL
~ - PyType_Ready always sets this value (it should be NULL)
? - PyType_Ready may set this value depending on other slots

Also see the inheritance column ("I").
```

**âIâ**: inheritance

```
X - type slot is inherited via *PyType_Ready* if defined with a *NULL* value
% - the slots of the sub-struct are inherited individually
G - inherited, but only in combination with other slots; see the slot's description
? - it's complicated; see the slot's description
```

Note that some slots are effectively inherited through the normal
attribute lookup chain.

### sub-slots[Â¶](#sub-slots "Link to this heading")

| Slot | [Type](#slot-typedefs-table) | special methods |
| --- | --- | --- |
| [`am_await`](#c.PyAsyncMethods.am_await "PyAsyncMethods.am_await") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_await\_\_ |
| [`am_aiter`](#c.PyAsyncMethods.am_aiter "PyAsyncMethods.am_aiter") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_aiter\_\_ |
| [`am_anext`](#c.PyAsyncMethods.am_anext "PyAsyncMethods.am_anext") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_anext\_\_ |
| [`am_send`](#c.PyAsyncMethods.am_send "PyAsyncMethods.am_send") | [`sendfunc`](#c.sendfunc "sendfunc") |  |
|  | | |
| [`nb_add`](#c.PyNumberMethods.nb_add "PyNumberMethods.nb_add") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_add\_\_ \_\_radd\_\_ |
| [`nb_inplace_add`](#c.PyNumberMethods.nb_inplace_add "PyNumberMethods.nb_inplace_add") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_iadd\_\_ |
| [`nb_subtract`](#c.PyNumberMethods.nb_subtract "PyNumberMethods.nb_subtract") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_sub\_\_ \_\_rsub\_\_ |
| [`nb_inplace_subtract`](#c.PyNumberMethods.nb_inplace_subtract "PyNumberMethods.nb_inplace_subtract") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_isub\_\_ |
| [`nb_multiply`](#c.PyNumberMethods.nb_multiply "PyNumberMethods.nb_multiply") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_mul\_\_ \_\_rmul\_\_ |
| [`nb_inplace_multiply`](#c.PyNumberMethods.nb_inplace_multiply "PyNumberMethods.nb_inplace_multiply") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_imul\_\_ |
| [`nb_remainder`](#c.PyNumberMethods.nb_remainder "PyNumberMethods.nb_remainder") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_mod\_\_ \_\_rmod\_\_ |
| [`nb_inplace_remainder`](#c.PyNumberMethods.nb_inplace_remainder "PyNumberMethods.nb_inplace_remainder") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_imod\_\_ |
| [`nb_divmod`](#c.PyNumberMethods.nb_divmod "PyNumberMethods.nb_divmod") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_divmod\_\_ \_\_rdivmod\_\_ |
| [`nb_power`](#c.PyNumberMethods.nb_power "PyNumberMethods.nb_power") | [`ternaryfunc`](#c.ternaryfunc "ternaryfunc") | \_\_pow\_\_ \_\_rpow\_\_ |
| [`nb_inplace_power`](#c.PyNumberMethods.nb_inplace_power "PyNumberMethods.nb_inplace_power") | [`ternaryfunc`](#c.ternaryfunc "ternaryfunc") | \_\_ipow\_\_ |
| [`nb_negative`](#c.PyNumberMethods.nb_negative "PyNumberMethods.nb_negative") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_neg\_\_ |
| [`nb_positive`](#c.PyNumberMethods.nb_positive "PyNumberMethods.nb_positive") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_pos\_\_ |
| [`nb_absolute`](#c.PyNumberMethods.nb_absolute "PyNumberMethods.nb_absolute") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_abs\_\_ |
| [`nb_bool`](#c.PyNumberMethods.nb_bool "PyNumberMethods.nb_bool") | [`inquiry`](gcsupport.html#c.inquiry "inquiry") | \_\_bool\_\_ |
| [`nb_invert`](#c.PyNumberMethods.nb_invert "PyNumberMethods.nb_invert") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_invert\_\_ |
| [`nb_lshift`](#c.PyNumberMethods.nb_lshift "PyNumberMethods.nb_lshift") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_lshift\_\_ \_\_rlshift\_\_ |
| [`nb_inplace_lshift`](#c.PyNumberMethods.nb_inplace_lshift "PyNumberMethods.nb_inplace_lshift") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_ilshift\_\_ |
| [`nb_rshift`](#c.PyNumberMethods.nb_rshift "PyNumberMethods.nb_rshift") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_rshift\_\_ \_\_rrshift\_\_ |
| [`nb_inplace_rshift`](#c.PyNumberMethods.nb_inplace_rshift "PyNumberMethods.nb_inplace_rshift") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_irshift\_\_ |
| [`nb_and`](#c.PyNumberMethods.nb_and "PyNumberMethods.nb_and") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_and\_\_ \_\_rand\_\_ |
| [`nb_inplace_and`](#c.PyNumberMethods.nb_inplace_and "PyNumberMethods.nb_inplace_and") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_iand\_\_ |
| [`nb_xor`](#c.PyNumberMethods.nb_xor "PyNumberMethods.nb_xor") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_xor\_\_ \_\_rxor\_\_ |
| [`nb_inplace_xor`](#c.PyNumberMethods.nb_inplace_xor "PyNumberMethods.nb_inplace_xor") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_ixor\_\_ |
| [`nb_or`](#c.PyNumberMethods.nb_or "PyNumberMethods.nb_or") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_or\_\_ \_\_ror\_\_ |
| [`nb_inplace_or`](#c.PyNumberMethods.nb_inplace_or "PyNumberMethods.nb_inplace_or") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_ior\_\_ |
| [`nb_int`](#c.PyNumberMethods.nb_int "PyNumberMethods.nb_int") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_int\_\_ |
| [`nb_reserved`](#c.PyNumberMethods.nb_reserved "PyNumberMethods.nb_reserved") | void \* |  |
| [`nb_float`](#c.PyNumberMethods.nb_float "PyNumberMethods.nb_float") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_float\_\_ |
| [`nb_floor_divide`](#c.PyNumberMethods.nb_floor_divide "PyNumberMethods.nb_floor_divide") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_floordiv\_\_ |
| [`nb_inplace_floor_divide`](#c.PyNumberMethods.nb_inplace_floor_divide "PyNumberMethods.nb_inplace_floor_divide") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_ifloordiv\_\_ |
| [`nb_true_divide`](#c.PyNumberMethods.nb_true_divide "PyNumberMethods.nb_true_divide") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_truediv\_\_ |
| [`nb_inplace_true_divide`](#c.PyNumberMethods.nb_inplace_true_divide "PyNumberMethods.nb_inplace_true_divide") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_itruediv\_\_ |
| [`nb_index`](#c.PyNumberMethods.nb_index "PyNumberMethods.nb_index") | [`unaryfunc`](#c.unaryfunc "unaryfunc") | \_\_index\_\_ |
| [`nb_matrix_multiply`](#c.PyNumberMethods.nb_matrix_multiply "PyNumberMethods.nb_matrix_multiply") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_matmul\_\_ \_\_rmatmul\_\_ |
| [`nb_inplace_matrix_multiply`](#c.PyNumberMethods.nb_inplace_matrix_multiply "PyNumberMethods.nb_inplace_matrix_multiply") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_imatmul\_\_ |
|  | | |
| [`mp_length`](#c.PyMappingMethods.mp_length "PyMappingMethods.mp_length") | [`lenfunc`](#c.lenfunc "lenfunc") | \_\_len\_\_ |
| [`mp_subscript`](#c.PyMappingMethods.mp_subscript "PyMappingMethods.mp_subscript") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_getitem\_\_ |
| [`mp_ass_subscript`](#c.PyMappingMethods.mp_ass_subscript "PyMappingMethods.mp_ass_subscript") | [`objobjargproc`](#c.objobjargproc "objobjargproc") | \_\_setitem\_\_, \_\_delitem\_\_ |
|  | | |
| [`sq_length`](#c.PySequenceMethods.sq_length "PySequenceMethods.sq_length") | [`lenfunc`](#c.lenfunc "lenfunc") | \_\_len\_\_ |
| [`sq_concat`](#c.PySequenceMethods.sq_concat "PySequenceMethods.sq_concat") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_add\_\_ |
| [`sq_repeat`](#c.PySequenceMethods.sq_repeat "PySequenceMethods.sq_repeat") | [`ssizeargfunc`](#c.ssizeargfunc "ssizeargfunc") | \_\_mul\_\_ |
| [`sq_item`](#c.PySequenceMethods.sq_item "PySequenceMethods.sq_item") | [`ssizeargfunc`](#c.ssizeargfunc "ssizeargfunc") | \_\_getitem\_\_ |
| [`sq_ass_item`](#c.PySequenceMethods.sq_ass_item "PySequenceMethods.sq_ass_item") | [`ssizeobjargproc`](#c.ssizeobjargproc "ssizeobjargproc") | \_\_setitem\_\_ \_\_delitem\_\_ |
| [`sq_contains`](#c.PySequenceMethods.sq_contains "PySequenceMethods.sq_contains") | [`objobjproc`](#c.objobjproc "objobjproc") | \_\_contains\_\_ |
| [`sq_inplace_concat`](#c.PySequenceMethods.sq_inplace_concat "PySequenceMethods.sq_inplace_concat") | [`binaryfunc`](#c.binaryfunc "binaryfunc") | \_\_iadd\_\_ |
| [`sq_inplace_repeat`](#c.PySequenceMethods.sq_inplace_repeat "PySequenceMethods.sq_inplace_repeat") | [`ssizeargfunc`](#c.ssizeargfunc "ssizeargfunc") | \_\_imul\_\_ |
|  | | |
| [`bf_getbuffer`](#c.PyBufferProcs.bf_getbuffer "PyBufferProcs.bf_getbuffer") | [`getbufferproc()`](#c.getbufferproc "getbufferproc") | \_\_buffer\_\_ |
| [`bf_releasebuffer`](#c.PyBufferProcs.bf_releasebuffer "PyBufferProcs.bf_releasebuffer") | [`releasebufferproc()`](#c.releasebufferproc "releasebufferproc") | \_\_release\_buffer\_\_ |

### slot typedefs[Â¶](#slot-typedefs "Link to this heading")

| typedef | Parameter Types | Return Type |
| --- | --- | --- |
| [`allocfunc`](#c.allocfunc "allocfunc") | [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") \*  [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`destructor`](#c.destructor "destructor") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | void |
| [`freefunc`](#c.freefunc "freefunc") | void \* | void |
| [`traverseproc`](gcsupport.html#c.traverseproc "traverseproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`visitproc`](gcsupport.html#c.visitproc "visitproc")  void \* | int |
| [`newfunc`](#c.newfunc "newfunc") | [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`initproc`](#c.initproc "initproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`reprfunc`](#c.reprfunc "reprfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`getattrfunc`](#c.getattrfunc "getattrfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  const char \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`setattrfunc`](#c.setattrfunc "setattrfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  const char \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`getattrofunc`](#c.getattrofunc "getattrofunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`setattrofunc`](#c.setattrofunc "setattrofunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`descrgetfunc`](#c.descrgetfunc "descrgetfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`descrsetfunc`](#c.descrsetfunc "descrsetfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`hashfunc`](#c.hashfunc "hashfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | Py\_hash\_t |
| [`richcmpfunc`](#c.richcmpfunc "richcmpfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  int | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`getiterfunc`](#c.getiterfunc "getiterfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`iternextfunc`](#c.iternextfunc "iternextfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`lenfunc`](#c.lenfunc "lenfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") |
| [`getbufferproc`](#c.getbufferproc "getbufferproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`Py_buffer`](buffer.html#c.Py_buffer "Py_buffer") \*  int | int |
| [`releasebufferproc`](#c.releasebufferproc "releasebufferproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`Py_buffer`](buffer.html#c.Py_buffer "Py_buffer") \* | void |
| [`inquiry`](gcsupport.html#c.inquiry "inquiry") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`unaryfunc`](#c.unaryfunc "unaryfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`binaryfunc`](#c.binaryfunc "binaryfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`ternaryfunc`](#c.ternaryfunc "ternaryfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`ssizeargfunc`](#c.ssizeargfunc "ssizeargfunc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") | [`PyObject`](structures.html#c.PyObject "PyObject") \* |
| [`ssizeobjargproc`](#c.ssizeobjargproc "ssizeobjargproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t")  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`objobjproc`](#c.objobjproc "objobjproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |
| [`objobjargproc`](#c.objobjargproc "objobjargproc") | [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \*  [`PyObject`](structures.html#c.PyObject "PyObject") \* | int |

See [Slot Type typedefs](#id6) below for more detail.

## PyTypeObject Definition[Â¶](#pytypeobject-definition "Link to this heading")

The structure definition for [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") can be found in
`Include/cpython/object.h`. For convenience of reference, this repeats the
definition found there:

```
typedef struct _typeobject {
    PyObject_VAR_HEAD
    const char *tp_name; /* For printing, in format "<module>.<name>" */
    Py_ssize_t tp_basicsize, tp_itemsize; /* For allocation */

    /* Methods to implement standard operations */

    destructor tp_dealloc;
    Py_ssize_t tp_vectorcall_offset;
    getattrfunc tp_getattr;
    setattrfunc tp_setattr;
    PyAsyncMethods *tp_as_async; /* formerly known as tp_compare (Python 2)
                                    or tp_reserved (Python 3) */
    reprfunc tp_repr;

    /* Method suites for standard classes */

    PyNumberMethods *tp_as_number;
    PySequenceMethods *tp_as_sequence;
    PyMappingMethods *tp_as_mapping;

    /* More standard operations (here for binary compatibility) */

    hashfunc tp_hash;
    ternaryfunc tp_call;
    reprfunc tp_str;
    getattrofunc tp_getattro;
    setattrofunc tp_setattro;

    /* Functions to access object as input/output buffer */
    PyBufferProcs *tp_as_buffer;

    /* Flags to define presence of optional/expanded features */
    unsigned long tp_flags;

    const char *tp_doc; /* Documentation string */

    /* Assigned meaning in release 2.0 */
    /* call function for all accessible objects */
    traverseproc tp_traverse;

    /* delete references to contained objects */
    inquiry tp_clear;

    /* Assigned meaning in release 2.1 */
    /* rich comparisons */
    richcmpfunc tp_richcompare;

    /* weak reference enabler */
    Py_ssize_t tp_weaklistoffset;

    /* Iterators */
    getiterfunc tp_iter;
    iternextfunc tp_iternext;

    /* Attribute descriptor and subclassing stuff */
    PyMethodDef *tp_methods;
    PyMemberDef *tp_members;
    PyGetSetDef *tp_getset;
    // Strong reference on a heap type, borrowed reference on a static type
    PyTypeObject *tp_base;
    PyObject *tp_dict;
    descrgetfunc tp_descr_get;
    descrsetfunc tp_descr_set;
    Py_ssize_t tp_dictoffset;
    initproc tp_init;
    allocfunc tp_alloc;
    newfunc tp_new;
    freefunc tp_free; /* Low-level free-memory routine */
    inquiry tp_is_gc; /* For PyObject_IS_GC */
    PyObject *tp_bases;
    PyObject *tp_mro; /* method resolution order */
    PyObject *tp_cache; /* no longer used */
    void *tp_subclasses;  /* for static builtin types this is an index */
    PyObject *tp_weaklist; /* not used for static builtin types */
    destructor tp_del;

    /* Type attribute cache version tag. Added in version 2.6.
     * If zero, the cache is invalid and must be initialized.
     */
    unsigned int tp_version_tag;

    destructor tp_finalize;
    vectorcallfunc tp_vectorcall;

    /* bitset of which type-watchers care about this type */
    unsigned char tp_watched;

    /* Number of tp_version_tag values used.
     * Set to _Py_ATTR_CACHE_UNUSED if the attribute cache is
     * disabled for this type (e.g. due to custom MRO entries).
     * Otherwise, limited to MAX_VERSIONS_PER_CLASS (defined elsewhere).
     */
    uint16_t tp_versions_used;
} PyTypeObject;
```

## PyObject Slots[Â¶](#pyobject-slots "Link to this heading")

The type object structure extends the [`PyVarObject`](structures.html#c.PyVarObject "PyVarObject") structure. The
[`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") field is used for dynamic types (created by `type_new()`,
usually called from a class statement). Note that [`PyType_Type`](type.html#c.PyType_Type "PyType_Type") (the
metatype) initializes [`tp_itemsize`](#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize"), which means that its instances (i.e.
type objects) *must* have the `ob_size` field.

[`PyObject.ob_refcnt`](structures.html#c.PyObject.ob_refcnt "PyObject.ob_refcnt")

> The type objectâs reference count is initialized to `1` by the
> `PyObject_HEAD_INIT` macro. Note that for [statically allocated type
> objects](#static-types), the typeâs instances (objects whose [`ob_type`](structures.html#c.PyObject.ob_type "PyObject.ob_type")
> points back to the type) do *not* count as references. But for
> [dynamically allocated type objects](#heap-types), the instances *do*
> count as references.
>
> **Inheritance:**
>
> This field is not inherited by subtypes.

[`PyObject.ob_type`](structures.html#c.PyObject.ob_type "PyObject.ob_type")

> This is the typeâs type, in other words its metatype. It is initialized by the
> argument to the `PyObject_HEAD_INIT` macro, and its value should normally be
> `&PyType_Type`. However, for dynamically loadable extension modules that must
> be usable on Windows (at least), the compiler complains that this is not a valid
> initializer. Therefore, the convention is to pass `NULL` to the
> `PyObject_HEAD_INIT` macro and to initialize this field explicitly at the
> start of the moduleâs initialization function, before doing anything else. This
> is typically done like this:
>
> ```
> Foo_Type.ob_type = &PyType_Type;
> ```
>
> This should be done before any instances of the type are created.
> [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") checks if [`ob_type`](structures.html#c.PyObject.ob_type "PyObject.ob_type") is `NULL`, and if so,
> initializes it to the `ob_type` field of the base class.
> `PyType_Ready()` will not change this field if it is non-zero.
>
> **Inheritance:**
>
> This field is inherited by subtypes.

## PyVarObject Slots[Â¶](#pyvarobject-slots "Link to this heading")

[`PyVarObject.ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size")

> For [statically allocated type objects](#static-types), this should be
> initialized to zero. For [dynamically allocated type objects](#heap-types), this field has a special internal meaning.
>
> This field should be accessed using the [`Py_SIZE()`](structures.html#c.Py_SIZE "Py_SIZE") macro.
>
> **Inheritance:**
>
> This field is not inherited by subtypes.

## PyTypeObject Slots[Â¶](#pytypeobject-slots "Link to this heading")

Each slot has a section describing inheritance. If [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready")
may set a value when the field is set to `NULL` then there will also be
a âDefaultâ section. (Note that many fields set on [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type")
and [`PyType_Type`](type.html#c.PyType_Type "PyType_Type") effectively act as defaults.)

const char \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_name[Â¶](#c.PyTypeObject.tp_name "Link to this definition")
:   Pointer to a NUL-terminated string containing the name of the type. For types
    that are accessible as module globals, the string should be the full module
    name, followed by a dot, followed by the type name; for built-in types, it
    should be just the type name. If the module is a submodule of a package, the
    full package name is part of the full module name. For example, a type named
    `T` defined in module `M` in subpackage `Q` in package `P`
    should have the [`tp_name`](#c.PyTypeObject.tp_name "PyTypeObject.tp_name") initializer `"P.Q.M.T"`.

    For [dynamically allocated type objects](#heap-types),
    this should just be the type name, and
    the module name explicitly stored in the type dict as the value for key
    `'__module__'`.

    For [statically allocated type objects](#static-types),
    the *tp\_name* field should contain a dot.
    Everything before the last dot is made accessible as the [`__module__`](../reference/datamodel.html#type.__module__ "type.__module__")
    attribute, and everything after the last dot is made accessible as the
    [`__name__`](../reference/datamodel.html#type.__name__ "type.__name__") attribute.

    If no dot is present, the entire [`tp_name`](#c.PyTypeObject.tp_name "PyTypeObject.tp_name") field is made accessible as the
    [`__name__`](../reference/datamodel.html#type.__name__ "type.__name__") attribute, and the [`__module__`](../reference/datamodel.html#type.__module__ "type.__module__") attribute is undefined
    (unless explicitly set in the dictionary, as explained above). This means your
    type will be impossible to pickle. Additionally, it will not be listed in
    module documentations created with pydoc.

    This field must not be `NULL`. It is the only required field
    in [`PyTypeObject()`](type.html#c.PyTypeObject "PyTypeObject") (other than potentially
    [`tp_itemsize`](#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize")).

    **Inheritance:**

    This field is not inherited by subtypes.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_basicsize[Â¶](#c.PyTypeObject.tp_basicsize "Link to this definition")

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_itemsize[Â¶](#c.PyTypeObject.tp_itemsize "Link to this definition")
:   These fields allow calculating the size in bytes of instances of the type.

    There are two kinds of types: types with fixed-length instances have a zero
    `tp_itemsize` field, types with variable-length instances have a non-zero
    `tp_itemsize` field. For a type with fixed-length instances, all
    instances have the same size, given in `tp_basicsize`.
    (Exceptions to this rule can be made using
    [`PyUnstable_Object_GC_NewWithExtraData()`](gcsupport.html#c.PyUnstable_Object_GC_NewWithExtraData "PyUnstable_Object_GC_NewWithExtraData").)

    For a type with variable-length instances, the instances must have an
    [`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") field, and the instance size is
    `tp_basicsize` plus N times `tp_itemsize`,
    where N is the âlengthâ of the object.

    Functions like [`PyObject_NewVar()`](allocation.html#c.PyObject_NewVar "PyObject_NewVar") will take the value of N as an
    argument, and store in the instanceâs [`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") field.
    Note that the `ob_size` field may later be used for
    other purposes. For example, [`int`](../library/functions.html#int "int") instances use the bits of
    `ob_size` in an implementation-defined
    way; the underlying storage and its size should be accessed using
    [`PyLong_Export()`](long.html#c.PyLong_Export "PyLong_Export").

    Note

    The [`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") field should be accessed using
    the [`Py_SIZE()`](structures.html#c.Py_SIZE "Py_SIZE") and [`Py_SET_SIZE()`](structures.html#c.Py_SET_SIZE "Py_SET_SIZE") macros.

    Also, the presence of an [`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") field in the
    instance layout doesnât mean that the instance structure is variable-length.
    For example, the [`list`](../library/stdtypes.html#list "list") type has fixed-length instances, yet those
    instances have a `ob_size` field.
    (As with [`int`](../library/functions.html#int "int"), avoid reading listsâ `ob_size` directly.
    Call [`PyList_Size()`](list.html#c.PyList_Size "PyList_Size") instead.)

    The `tp_basicsize` includes size needed for data of the typeâs
    [`tp_base`](#c.PyTypeObject.tp_base "PyTypeObject.tp_base"), plus any extra data needed
    by each instance.

    The correct way to set `tp_basicsize` is to use the
    `sizeof` operator on the struct used to declare the instance layout.
    This struct must include the struct used to declare the base type.
    In other words, `tp_basicsize` must be greater than or equal
    to the baseâs `tp_basicsize`.

    Since every type is a subtype of [`object`](../library/functions.html#object "object"), this struct must
    include [`PyObject`](structures.html#c.PyObject "PyObject") or [`PyVarObject`](structures.html#c.PyVarObject "PyVarObject") (depending on
    whether [`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") should be included). These are
    usually defined by the macro [`PyObject_HEAD`](structures.html#c.PyObject_HEAD "PyObject_HEAD") or
    [`PyObject_VAR_HEAD`](structures.html#c.PyObject_VAR_HEAD "PyObject_VAR_HEAD"), respectively.

    The basic size does not include the GC header size, as that header is not
    part of [`PyObject_HEAD`](structures.html#c.PyObject_HEAD "PyObject_HEAD").

    For cases where struct used to declare the base type is unknown,
    see [`PyType_Spec.basicsize`](type.html#c.PyType_Spec.basicsize "PyType_Spec.basicsize") and [`PyType_FromMetaclass()`](type.html#c.PyType_FromMetaclass "PyType_FromMetaclass").

    Notes about alignment:

    * `tp_basicsize` must be a multiple of `_Alignof(PyObject)`.
      When using `sizeof` on a `struct` that includes
      [`PyObject_HEAD`](structures.html#c.PyObject_HEAD "PyObject_HEAD"), as recommended, the compiler ensures this.
      When not using a C `struct`, or when using compiler
      extensions like `__attribute__((packed))`, it is up to you.
    * If the variable items require a particular alignment,
      `tp_basicsize` and `tp_itemsize` must each be a
      multiple of that alignment.
      For example, if a typeâs variable part stores a `double`, it is
      your responsibility that both fields are a multiple of
      `_Alignof(double)`.

    **Inheritance:**

    These fields are inherited separately by subtypes.
    (That is, if the field is set to zero, [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") will copy
    the value from the base type, indicating that the instances do not
    need additional storage.)

    If the base type has a non-zero [`tp_itemsize`](#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize"), it is generally not safe to set
    `tp_itemsize` to a different non-zero value in a subtype (though this
    depends on the implementation of the base type).

[destructor](#c.destructor "destructor") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_dealloc[Â¶](#c.PyTypeObject.tp_dealloc "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_dealloc` is part of the [Stable ABI](stable.html#stable).*

    A pointer to the instance destructor function. The function signature is:

    ```
    void tp_dealloc(PyObject *self);
    ```

    The destructor function should remove all references which the instance owns
    (e.g., call [`Py_CLEAR()`](refcounting.html#c.Py_CLEAR "Py_CLEAR")), free all memory buffers owned by the
    instance, and call the typeâs [`tp_free`](#c.PyTypeObject.tp_free "PyTypeObject.tp_free") function to
    free the object itself.

    If you may call functions that may set the error indicator, you must use
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException") and [`PyErr_SetRaisedException()`](exceptions.html#c.PyErr_SetRaisedException "PyErr_SetRaisedException")
    to ensure you donât clobber a preexisting error indicator (the deallocation
    could have occurred while processing a different error):

    ```
    static void
    foo_dealloc(foo_object *self)
    {
        PyObject *et, *ev, *etb;
        PyObject *exc = PyErr_GetRaisedException();
        ...
        PyErr_SetRaisedException(exc);
    }
    ```

    The dealloc handler itself must not raise an exception; if it hits an error
    case it should call [`PyErr_FormatUnraisable()`](exceptions.html#c.PyErr_FormatUnraisable "PyErr_FormatUnraisable") to log (and clear) an
    unraisable exception.

    No guarantees are made about when an object is destroyed, except:

    * Python will destroy an object immediately or some time after the final
      reference to the object is deleted, unless its finalizer
      ([`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize")) subsequently resurrects the
      object.
    * An object will not be destroyed while it is being automatically finalized
      ([`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize")) or automatically cleared
      ([`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")).

    CPython currently destroys an object immediately from [`Py_DECREF()`](refcounting.html#c.Py_DECREF "Py_DECREF")
    when the new reference count is zero, but this may change in a future
    version.

    It is recommended to call [`PyObject_CallFinalizerFromDealloc()`](lifecycle.html#c.PyObject_CallFinalizerFromDealloc "PyObject_CallFinalizerFromDealloc") at the
    beginning of `tp_dealloc` to guarantee that the object is always
    finalized before destruction.

    If the type supports garbage collection (the [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC")
    flag is set), the destructor should call [`PyObject_GC_UnTrack()`](gcsupport.html#c.PyObject_GC_UnTrack "PyObject_GC_UnTrack")
    before clearing any member fields.

    It is permissible to call [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") from
    `tp_dealloc` to reduce code duplication and to guarantee that the
    object is always cleared before destruction. Beware that
    `tp_clear` might have already been called.

    If the type is heap allocated ([`Py_TPFLAGS_HEAPTYPE`](#c.Py_TPFLAGS_HEAPTYPE "Py_TPFLAGS_HEAPTYPE")), the
    deallocator should release the owned reference to its type object (via
    [`Py_DECREF()`](refcounting.html#c.Py_DECREF "Py_DECREF")) after calling the type deallocator. See the example
    code below.:

    ```
    static void
    foo_dealloc(PyObject *op)
    {
       foo_object *self = (foo_object *) op;
       PyObject_GC_UnTrack(self);
       Py_CLEAR(self->ref);
       Py_TYPE(self)->tp_free(self);
    }
    ```

    `tp_dealloc` must leave the exception status unchanged. If it
    needs to call something that might raise an exception, the exception state
    must be backed up first and restored later (after logging any exceptions
    with [`PyErr_WriteUnraisable()`](exceptions.html#c.PyErr_WriteUnraisable "PyErr_WriteUnraisable")).

    Example:

    ```
    static void
    foo_dealloc(PyObject *self)
    {
        PyObject *exc = PyErr_GetRaisedException();

        if (PyObject_CallFinalizerFromDealloc(self) < 0) {
            // self was resurrected.
            goto done;
        }

        PyTypeObject *tp = Py_TYPE(self);

        if (tp->tp_flags & Py_TPFLAGS_HAVE_GC) {
            PyObject_GC_UnTrack(self);
        }

        // Optional, but convenient to avoid code duplication.
        if (tp->tp_clear && tp->tp_clear(self) < 0) {
            PyErr_WriteUnraisable(self);
        }

        // Any additional destruction goes here.

        tp->tp_free(self);
        self = NULL;  // In case PyErr_WriteUnraisable() is called below.

        if (tp->tp_flags & Py_TPFLAGS_HEAPTYPE) {
            Py_CLEAR(tp);
        }

    done:
        // Optional, if something was called that might have raised an
        // exception.
        if (PyErr_Occurred()) {
            PyErr_WriteUnraisable(self);
        }
        PyErr_SetRaisedException(exc);
    }
    ```

    `tp_dealloc` may be called from
    any Python thread, not just the thread which created the object (if the
    object becomes part of a refcount cycle, that cycle might be collected by
    a garbage collection on any thread). This is not a problem for Python
    API calls, since the thread on which `tp_dealloc` is called
    with an [attached thread state](../glossary.html#term-attached-thread-state). However, if the object being
    destroyed in turn destroys objects from some other C library, care
    should be taken to ensure that destroying those objects on the thread
    which called `tp_dealloc` will not violate any assumptions of
    the library.

    **Inheritance:**

    This field is inherited by subtypes.

    See also

    [Object Life Cycle](lifecycle.html#life-cycle) for details about how this slot relates to other slots.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_vectorcall\_offset[Â¶](#c.PyTypeObject.tp_vectorcall_offset "Link to this definition")
:   An optional offset to a per-instance function that implements calling
    the object using the [vectorcall protocol](call.html#vectorcall),
    a more efficient alternative
    of the simpler [`tp_call`](#c.PyTypeObject.tp_call "PyTypeObject.tp_call").

    This field is only used if the flag [`Py_TPFLAGS_HAVE_VECTORCALL`](#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL")
    is set. If so, this must be a positive integer containing the offset in the
    instance of a [`vectorcallfunc`](call.html#c.vectorcallfunc "vectorcallfunc") pointer.

    The *vectorcallfunc* pointer may be `NULL`, in which case the instance behaves
    as if [`Py_TPFLAGS_HAVE_VECTORCALL`](#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL") was not set: calling the instance
    falls back to [`tp_call`](#c.PyTypeObject.tp_call "PyTypeObject.tp_call").

    Any class that sets `Py_TPFLAGS_HAVE_VECTORCALL` must also set
    [`tp_call`](#c.PyTypeObject.tp_call "PyTypeObject.tp_call") and make sure its behaviour is consistent
    with the *vectorcallfunc* function.
    This can be done by setting *tp\_call* to [`PyVectorcall_Call()`](call.html#c.PyVectorcall_Call "PyVectorcall_Call").

    Changed in version 3.8: Before version 3.8, this slot was named `tp_print`.
    In Python 2.x, it was used for printing to a file.
    In Python 3.0 to 3.7, it was unused.

    Changed in version 3.12: Before version 3.12, it was not recommended for
    [mutable heap types](#heap-types) to implement the vectorcall
    protocol.
    When a user sets [`__call__`](../reference/datamodel.html#object.__call__ "object.__call__") in Python code, only *tp\_call* is
    updated, likely making it inconsistent with the vectorcall function.
    Since 3.12, setting `__call__` will disable vectorcall optimization
    by clearing the [`Py_TPFLAGS_HAVE_VECTORCALL`](#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL") flag.

    **Inheritance:**

    This field is always inherited.
    However, the [`Py_TPFLAGS_HAVE_VECTORCALL`](#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL") flag is not
    always inherited. If itâs not set, then the subclass wonât use
    [vectorcall](call.html#vectorcall), except when
    [`PyVectorcall_Call()`](call.html#c.PyVectorcall_Call "PyVectorcall_Call") is explicitly called.

[getattrfunc](#c.getattrfunc "getattrfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_getattr[Â¶](#c.PyTypeObject.tp_getattr "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_getattr` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to the get-attribute-string function.

    This field is deprecated. When it is defined, it should point to a function
    that acts the same as the [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro") function, but taking a C string
    instead of a Python string object to give the attribute name.

    **Inheritance:**

    Group: [`tp_getattr`](#c.PyTypeObject.tp_getattr "PyTypeObject.tp_getattr"), [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro")

    This field is inherited by subtypes together with [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro"): a subtype
    inherits both [`tp_getattr`](#c.PyTypeObject.tp_getattr "PyTypeObject.tp_getattr") and `tp_getattro` from its base type when
    the subtypeâs `tp_getattr` and `tp_getattro` are both `NULL`.

[setattrfunc](#c.setattrfunc "setattrfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_setattr[Â¶](#c.PyTypeObject.tp_setattr "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_setattr` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to the function for setting and deleting attributes.

    This field is deprecated. When it is defined, it should point to a function
    that acts the same as the [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro") function, but taking a C string
    instead of a Python string object to give the attribute name.

    **Inheritance:**

    Group: [`tp_setattr`](#c.PyTypeObject.tp_setattr "PyTypeObject.tp_setattr"), [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro")

    This field is inherited by subtypes together with [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro"): a subtype
    inherits both [`tp_setattr`](#c.PyTypeObject.tp_setattr "PyTypeObject.tp_setattr") and `tp_setattro` from its base type when
    the subtypeâs `tp_setattr` and `tp_setattro` are both `NULL`.

[PyAsyncMethods](#c.PyAsyncMethods "PyAsyncMethods") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_as\_async[Â¶](#c.PyTypeObject.tp_as_async "Link to this definition")
:   Pointer to an additional structure that contains fields relevant only to
    objects which implement [awaitable](../glossary.html#term-awaitable) and [asynchronous iterator](../glossary.html#term-asynchronous-iterator)
    protocols at the C-level. See [Async Object Structures](#async-structs) for details.

    Added in version 3.5: Formerly known as `tp_compare` and `tp_reserved`.

    **Inheritance:**

    The [`tp_as_async`](#c.PyTypeObject.tp_as_async "PyTypeObject.tp_as_async") field is not inherited,
    but the contained fields are inherited individually.

[reprfunc](#c.reprfunc "reprfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_repr[Â¶](#c.PyTypeObject.tp_repr "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_repr` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function that implements the built-in function
    [`repr()`](../library/functions.html#repr "repr").

    The signature is the same as for [`PyObject_Repr()`](object.html#c.PyObject_Repr "PyObject_Repr"):

    ```
    PyObject *tp_repr(PyObject *self);
    ```

    The function must return a string or a Unicode object. Ideally,
    this function should return a string that, when passed to
    [`eval()`](../library/functions.html#eval "eval"), given a suitable environment, returns an object with the
    same value. If this is not feasible, it should return a string starting with
    `'<'` and ending with `'>'` from which both the type and the value of the
    object can be deduced.

    **Inheritance:**

    This field is inherited by subtypes.

    **Default:**

    When this field is not set, a string of the form `<%s object at %p>` is
    returned, where `%s` is replaced by the type name, and `%p` by the objectâs
    memory address.

[PyNumberMethods](#c.PyNumberMethods "PyNumberMethods") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_as\_number[Â¶](#c.PyTypeObject.tp_as_number "Link to this definition")
:   Pointer to an additional structure that contains fields relevant only to
    objects which implement the number protocol. These fields are documented in
    [Number Object Structures](#number-structs).

    **Inheritance:**

    The [`tp_as_number`](#c.PyTypeObject.tp_as_number "PyTypeObject.tp_as_number") field is not inherited, but the contained fields are
    inherited individually.

[PySequenceMethods](#c.PySequenceMethods "PySequenceMethods") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_as\_sequence[Â¶](#c.PyTypeObject.tp_as_sequence "Link to this definition")
:   Pointer to an additional structure that contains fields relevant only to
    objects which implement the sequence protocol. These fields are documented
    in [Sequence Object Structures](#sequence-structs).

    **Inheritance:**

    The [`tp_as_sequence`](#c.PyTypeObject.tp_as_sequence "PyTypeObject.tp_as_sequence") field is not inherited, but the contained fields
    are inherited individually.

[PyMappingMethods](#c.PyMappingMethods "PyMappingMethods") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_as\_mapping[Â¶](#c.PyTypeObject.tp_as_mapping "Link to this definition")
:   Pointer to an additional structure that contains fields relevant only to
    objects which implement the mapping protocol. These fields are documented in
    [Mapping Object Structures](#mapping-structs).

    **Inheritance:**

    The [`tp_as_mapping`](#c.PyTypeObject.tp_as_mapping "PyTypeObject.tp_as_mapping") field is not inherited, but the contained fields
    are inherited individually.

[hashfunc](#c.hashfunc "hashfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_hash[Â¶](#c.PyTypeObject.tp_hash "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_hash` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function that implements the built-in function
    [`hash()`](../library/functions.html#hash "hash").

    The signature is the same as for [`PyObject_Hash()`](object.html#c.PyObject_Hash "PyObject_Hash"):

    ```
    Py_hash_t tp_hash(PyObject *);
    ```

    The value `-1` should not be returned as a
    normal return value; when an error occurs during the computation of the hash
    value, the function should set an exception and return `-1`.

    When this field is not set (*and* [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare") is not set),
    an attempt to take the hash of the object raises [`TypeError`](../library/exceptions.html#TypeError "TypeError").
    This is the same as setting it to [`PyObject_HashNotImplemented()`](object.html#c.PyObject_HashNotImplemented "PyObject_HashNotImplemented").

    This field can be set explicitly to [`PyObject_HashNotImplemented()`](object.html#c.PyObject_HashNotImplemented "PyObject_HashNotImplemented") to
    block inheritance of the hash method from a parent type. This is interpreted
    as the equivalent of `__hash__ = None` at the Python level, causing
    `isinstance(o, collections.Hashable)` to correctly return `False`. Note
    that the converse is also true - setting `__hash__ = None` on a class at
    the Python level will result in the `tp_hash` slot being set to
    `PyObject_HashNotImplemented()`.

    **Inheritance:**

    Group: [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash"), [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare")

    This field is inherited by subtypes together with
    [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare"): a subtype inherits both of
    `tp_richcompare` and [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash"), when the subtypeâs
    `tp_richcompare` and `tp_hash` are both `NULL`.

    **Default:**

    [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type") uses [`PyObject_GenericHash()`](hash.html#c.PyObject_GenericHash "PyObject_GenericHash").

[ternaryfunc](#c.ternaryfunc "ternaryfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_call[Â¶](#c.PyTypeObject.tp_call "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_call` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function that implements calling the object. This
    should be `NULL` if the object is not callable. The signature is the same as
    for [`PyObject_Call()`](call.html#c.PyObject_Call "PyObject_Call"):

    ```
    PyObject *tp_call(PyObject *self, PyObject *args, PyObject *kwargs);
    ```

    **Inheritance:**

    This field is inherited by subtypes.

[reprfunc](#c.reprfunc "reprfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_str[Â¶](#c.PyTypeObject.tp_str "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_str` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function that implements the built-in operation
    [`str()`](../library/stdtypes.html#str "str"). (Note that [`str`](../library/stdtypes.html#str "str") is a type now, and `str()` calls the
    constructor for that type. This constructor calls [`PyObject_Str()`](object.html#c.PyObject_Str "PyObject_Str") to do
    the actual work, and `PyObject_Str()` will call this handler.)

    The signature is the same as for [`PyObject_Str()`](object.html#c.PyObject_Str "PyObject_Str"):

    ```
    PyObject *tp_str(PyObject *self);
    ```

    The function must return a string or a Unicode object. It should be a âfriendlyâ string
    representation of the object, as this is the representation that will be used,
    among other things, by the [`print()`](../library/functions.html#print "print") function.

    **Inheritance:**

    This field is inherited by subtypes.

    **Default:**

    When this field is not set, [`PyObject_Repr()`](object.html#c.PyObject_Repr "PyObject_Repr") is called to return a string
    representation.

[getattrofunc](#c.getattrofunc "getattrofunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_getattro[Â¶](#c.PyTypeObject.tp_getattro "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_getattro` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to the get-attribute function.

    The signature is the same as for [`PyObject_GetAttr()`](object.html#c.PyObject_GetAttr "PyObject_GetAttr"):

    ```
    PyObject *tp_getattro(PyObject *self, PyObject *attr);
    ```

    It is usually convenient to set this field to [`PyObject_GenericGetAttr()`](object.html#c.PyObject_GenericGetAttr "PyObject_GenericGetAttr"),
    which implements the normal way of looking for object attributes.

    **Inheritance:**

    Group: [`tp_getattr`](#c.PyTypeObject.tp_getattr "PyTypeObject.tp_getattr"), [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro")

    This field is inherited by subtypes together with [`tp_getattr`](#c.PyTypeObject.tp_getattr "PyTypeObject.tp_getattr"): a subtype
    inherits both `tp_getattr` and [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro") from its base type when
    the subtypeâs `tp_getattr` and `tp_getattro` are both `NULL`.

    **Default:**

    [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type") uses [`PyObject_GenericGetAttr()`](object.html#c.PyObject_GenericGetAttr "PyObject_GenericGetAttr").

[setattrofunc](#c.setattrofunc "setattrofunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_setattro[Â¶](#c.PyTypeObject.tp_setattro "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_setattro` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to the function for setting and deleting attributes.

    The signature is the same as for [`PyObject_SetAttr()`](object.html#c.PyObject_SetAttr "PyObject_SetAttr"):

    ```
    int tp_setattro(PyObject *self, PyObject *attr, PyObject *value);
    ```

    In addition, setting *value* to `NULL` to delete an attribute must be
    supported. It is usually convenient to set this field to
    [`PyObject_GenericSetAttr()`](object.html#c.PyObject_GenericSetAttr "PyObject_GenericSetAttr"), which implements the normal
    way of setting object attributes.

    **Inheritance:**

    Group: [`tp_setattr`](#c.PyTypeObject.tp_setattr "PyTypeObject.tp_setattr"), [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro")

    This field is inherited by subtypes together with [`tp_setattr`](#c.PyTypeObject.tp_setattr "PyTypeObject.tp_setattr"): a subtype
    inherits both `tp_setattr` and [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro") from its base type when
    the subtypeâs `tp_setattr` and `tp_setattro` are both `NULL`.

    **Default:**

    [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type") uses [`PyObject_GenericSetAttr()`](object.html#c.PyObject_GenericSetAttr "PyObject_GenericSetAttr").

[PyBufferProcs](#c.PyBufferProcs "PyBufferProcs") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_as\_buffer[Â¶](#c.PyTypeObject.tp_as_buffer "Link to this definition")
:   Pointer to an additional structure that contains fields relevant only to objects
    which implement the buffer interface. These fields are documented in
    [Buffer Object Structures](#buffer-structs).

    **Inheritance:**

    The [`tp_as_buffer`](#c.PyTypeObject.tp_as_buffer "PyTypeObject.tp_as_buffer") field is not inherited,
    but the contained fields are inherited individually.

unsigned long [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_flags[Â¶](#c.PyTypeObject.tp_flags "Link to this definition")
:   This field is a bit mask of various flags. Some flags indicate variant
    semantics for certain situations; others are used to indicate that certain
    fields in the type object (or in the extension structures referenced via
    [`tp_as_number`](#c.PyTypeObject.tp_as_number "PyTypeObject.tp_as_number"), [`tp_as_sequence`](#c.PyTypeObject.tp_as_sequence "PyTypeObject.tp_as_sequence"), [`tp_as_mapping`](#c.PyTypeObject.tp_as_mapping "PyTypeObject.tp_as_mapping"), and
    [`tp_as_buffer`](#c.PyTypeObject.tp_as_buffer "PyTypeObject.tp_as_buffer")) that were historically not always present are valid; if
    such a flag bit is clear, the type fields it guards must not be accessed and
    must be considered to have a zero or `NULL` value instead.

    **Inheritance:**

    Inheritance of this field is complicated. Most flag bits are inherited
    individually, i.e. if the base type has a flag bit set, the subtype inherits
    this flag bit. The flag bits that pertain to extension structures are strictly
    inherited if the extension structure is inherited, i.e. the base typeâs value of
    the flag bit is copied into the subtype together with a pointer to the extension
    structure. The [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag bit is inherited together with
    the [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") and [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") fields, i.e. if the
    `Py_TPFLAGS_HAVE_GC` flag bit is clear in the subtype and the
    `tp_traverse` and `tp_clear` fields in the subtype exist and have
    `NULL` values.

    **Default:**

    [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type") uses
    `Py_TPFLAGS_DEFAULT | Py_TPFLAGS_BASETYPE`.

    **Bit Masks:**

    The following bit masks are currently defined; these can be ORed together using
    the `|` operator to form the value of the [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field. The macro
    [`PyType_HasFeature()`](type.html#c.PyType_HasFeature "PyType_HasFeature") takes a type and a flags value, *tp* and *f*, and
    checks whether `tp->tp_flags & f` is non-zero.

    Py\_TPFLAGS\_HEAPTYPE[Â¶](#c.Py_TPFLAGS_HEAPTYPE "Link to this definition")
    :   This bit is set when the type object itself is allocated on the heap, for
        example, types created dynamically using [`PyType_FromSpec()`](type.html#c.PyType_FromSpec "PyType_FromSpec"). In this
        case, the [`ob_type`](structures.html#c.PyObject.ob_type "PyObject.ob_type") field of its instances is considered a reference to
        the type, and the type object is INCREFâed when a new instance is created, and
        DECREFâed when an instance is destroyed (this does not apply to instances of
        subtypes; only the type referenced by the instanceâs ob\_type gets INCREFâed or
        DECREFâed). Heap types should also [support garbage collection](gcsupport.html#supporting-cycle-detection)
        as they can form a reference cycle with their own module object.

        **Inheritance:**

        ???

    Py\_TPFLAGS\_BASETYPE[Â¶](#c.Py_TPFLAGS_BASETYPE "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable).*

        This bit is set when the type can be used as the base type of another type. If
        this bit is clear, the type cannot be subtyped (similar to a âfinalâ class in
        Java).

        **Inheritance:**

        ???

    Py\_TPFLAGS\_READY[Â¶](#c.Py_TPFLAGS_READY "Link to this definition")
    :   This bit is set when the type object has been fully initialized by
        [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready").

        **Inheritance:**

        ???

    Py\_TPFLAGS\_READYING[Â¶](#c.Py_TPFLAGS_READYING "Link to this definition")
    :   This bit is set while [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") is in the process of initializing
        the type object.

        **Inheritance:**

        ???

    Py\_TPFLAGS\_HAVE\_GC[Â¶](#c.Py_TPFLAGS_HAVE_GC "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable).*

        This bit is set when the object supports garbage collection. If this bit
        is set, memory for new instances (see [`tp_alloc`](#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc"))
        must be allocated using [`PyObject_GC_New`](gcsupport.html#c.PyObject_GC_New "PyObject_GC_New") or
        [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") and deallocated (see
        [`tp_free`](#c.PyTypeObject.tp_free "PyTypeObject.tp_free")) using [`PyObject_GC_Del()`](gcsupport.html#c.PyObject_GC_Del "PyObject_GC_Del"). More
        information in section [Supporting Cyclic Garbage Collection](gcsupport.html#supporting-cycle-detection).

        **Inheritance:**

        Group: [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC"), [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse"), [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")

        The [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag bit is inherited
        together with the [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") and [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")
        fields, i.e. if the `Py_TPFLAGS_HAVE_GC` flag bit is
        clear in the subtype and the `tp_traverse` and
        `tp_clear` fields in the subtype exist and have `NULL`
        values.

    Py\_TPFLAGS\_DEFAULT[Â¶](#c.Py_TPFLAGS_DEFAULT "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable).*

        This is a bitmask of all the bits that pertain to the existence of certain
        fields in the type object and its extension structures. Currently, it includes
        the following bits: [`Py_TPFLAGS_HAVE_STACKLESS_EXTENSION`](#c.Py_TPFLAGS_HAVE_STACKLESS_EXTENSION "Py_TPFLAGS_HAVE_STACKLESS_EXTENSION").

        **Inheritance:**

        ???

    Py\_TPFLAGS\_METHOD\_DESCRIPTOR[Â¶](#c.Py_TPFLAGS_METHOD_DESCRIPTOR "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

        This bit indicates that objects behave like unbound methods.

        If this flag is set for `type(meth)`, then:

        * `meth.__get__(obj, cls)(*args, **kwds)` (with `obj` not None)
          must be equivalent to `meth(obj, *args, **kwds)`.
        * `meth.__get__(None, cls)(*args, **kwds)`
          must be equivalent to `meth(*args, **kwds)`.

        This flag enables an optimization for typical method calls like
        `obj.meth()`: it avoids creating a temporary âbound methodâ object for
        `obj.meth`.

        Added in version 3.8.

        **Inheritance:**

        This flag is never inherited by types without the
        [`Py_TPFLAGS_IMMUTABLETYPE`](#c.Py_TPFLAGS_IMMUTABLETYPE "Py_TPFLAGS_IMMUTABLETYPE") flag set. For extension types, it is
        inherited whenever [`tp_descr_get`](#c.PyTypeObject.tp_descr_get "PyTypeObject.tp_descr_get") is inherited.

    Py\_TPFLAGS\_MANAGED\_DICT[Â¶](#c.Py_TPFLAGS_MANAGED_DICT "Link to this definition")
    :   This bit indicates that instances of the class have a [`__dict__`](../reference/datamodel.html#object.__dict__ "object.__dict__")
        attribute, and that the space for the dictionary is managed by the VM.

        If this flag is set, [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") should also be set.

        The type traverse function must call [`PyObject_VisitManagedDict()`](object.html#c.PyObject_VisitManagedDict "PyObject_VisitManagedDict")
        and its clear function must call [`PyObject_ClearManagedDict()`](object.html#c.PyObject_ClearManagedDict "PyObject_ClearManagedDict").

        Added in version 3.12.

        **Inheritance:**

        This flag is inherited unless the
        [`tp_dictoffset`](#c.PyTypeObject.tp_dictoffset "PyTypeObject.tp_dictoffset") field is set in a superclass.

    Py\_TPFLAGS\_MANAGED\_WEAKREF[Â¶](#c.Py_TPFLAGS_MANAGED_WEAKREF "Link to this definition")
    :   This bit indicates that instances of the class should be weakly
        referenceable.

        Added in version 3.12.

        **Inheritance:**

        This flag is inherited unless the
        [`tp_weaklistoffset`](#c.PyTypeObject.tp_weaklistoffset "PyTypeObject.tp_weaklistoffset") field is set in a superclass.

    Py\_TPFLAGS\_ITEMS\_AT\_END[Â¶](#c.Py_TPFLAGS_ITEMS_AT_END "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

        Only usable with variable-size types, i.e. ones with non-zero
        [`tp_itemsize`](#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize").

        Indicates that the variable-sized portion of an instance of this type is
        at the end of the instanceâs memory area, at an offset of
        `Py_TYPE(obj)->tp_basicsize` (which may be different in each
        subclass).

        When setting this flag, be sure that all superclasses either
        use this memory layout, or are not variable-sized.
        Python does not check this.

        Added in version 3.12.

        **Inheritance:**

        This flag is inherited.

    Py\_TPFLAGS\_LONG\_SUBCLASS[Â¶](#c.Py_TPFLAGS_LONG_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_LIST\_SUBCLASS[Â¶](#c.Py_TPFLAGS_LIST_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_TUPLE\_SUBCLASS[Â¶](#c.Py_TPFLAGS_TUPLE_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_BYTES\_SUBCLASS[Â¶](#c.Py_TPFLAGS_BYTES_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_UNICODE\_SUBCLASS[Â¶](#c.Py_TPFLAGS_UNICODE_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_DICT\_SUBCLASS[Â¶](#c.Py_TPFLAGS_DICT_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_BASE\_EXC\_SUBCLASS[Â¶](#c.Py_TPFLAGS_BASE_EXC_SUBCLASS "Link to this definition")

    Py\_TPFLAGS\_TYPE\_SUBCLASS[Â¶](#c.Py_TPFLAGS_TYPE_SUBCLASS "Link to this definition")
    :   Functions such as [`PyLong_Check()`](long.html#c.PyLong_Check "PyLong_Check") will call [`PyType_FastSubclass()`](type.html#c.PyType_FastSubclass "PyType_FastSubclass")
        with one of these flags to quickly determine if a type is a subclass
        of a built-in type; such specific checks are faster than a generic
        check, like [`PyObject_IsInstance()`](object.html#c.PyObject_IsInstance "PyObject_IsInstance"). Custom types that inherit
        from built-ins should have their [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags")
        set appropriately, or the code that interacts with such types
        will behave differently depending on what kind of check is used.

    Py\_TPFLAGS\_HAVE\_FINALIZE[Â¶](#c.Py_TPFLAGS_HAVE_FINALIZE "Link to this definition")
    :   This bit is set when the [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") slot is present in the
        type structure.

        Added in version 3.4.

        Deprecated since version 3.8: This flag isnât necessary anymore, as the interpreter assumes the
        [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") slot is always present in the
        type structure.

    Py\_TPFLAGS\_HAVE\_VECTORCALL[Â¶](#c.Py_TPFLAGS_HAVE_VECTORCALL "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

        This bit is set when the class implements
        the [vectorcall protocol](call.html#vectorcall).
        See [`tp_vectorcall_offset`](#c.PyTypeObject.tp_vectorcall_offset "PyTypeObject.tp_vectorcall_offset") for details.

        **Inheritance:**

        This bit is inherited if [`tp_call`](#c.PyTypeObject.tp_call "PyTypeObject.tp_call") is also
        inherited.

        Added in version 3.8: as `_Py_TPFLAGS_HAVE_VECTORCALL`

        Changed in version 3.9.

        Renamed to the current name, without the leading underscore.
        The old provisional name is [soft deprecated](../glossary.html#term-soft-deprecated).

        Changed in version 3.12: This flag is now removed from a class when the classâs
        [`__call__()`](../reference/datamodel.html#object.__call__ "object.__call__") method is reassigned.

        This flag can now be inherited by mutable classes.

    Py\_TPFLAGS\_IMMUTABLETYPE[Â¶](#c.Py_TPFLAGS_IMMUTABLETYPE "Link to this definition")
    :   This bit is set for type objects that are immutable: type attributes cannot be set nor deleted.

        [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") automatically applies this flag to
        [static types](#static-types).

        **Inheritance:**

        This flag is not inherited.

        Added in version 3.10.

    Py\_TPFLAGS\_DISALLOW\_INSTANTIATION[Â¶](#c.Py_TPFLAGS_DISALLOW_INSTANTIATION "Link to this definition")
    :   Disallow creating instances of the type: set
        [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") to NULL and donât create the `__new__`
        key in the type dictionary.

        The flag must be set before creating the type, not after. For example, it
        must be set before [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") is called on the type.

        The flag is set automatically on [static types](#static-types) if
        [`tp_base`](#c.PyTypeObject.tp_base "PyTypeObject.tp_base") is NULL or `&PyBaseObject_Type` and
        [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") is NULL.

        **Inheritance:**

        This flag is not inherited.
        However, subclasses will not be instantiable unless they provide a
        non-NULL [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") (which is only possible
        via the C API).

        Note

        To disallow instantiating a class directly but allow instantiating
        its subclasses (e.g. for an [abstract base class](../glossary.html#term-abstract-base-class)),
        do not use this flag.
        Instead, make [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") only succeed for
        subclasses.

        Added in version 3.10.

    Py\_TPFLAGS\_MAPPING[Â¶](#c.Py_TPFLAGS_MAPPING "Link to this definition")
    :   This bit indicates that instances of the class may match mapping patterns
        when used as the subject of a [`match`](../reference/compound_stmts.html#match) block. It is automatically
        set when registering or subclassing [`collections.abc.Mapping`](../library/collections.abc.html#collections.abc.Mapping "collections.abc.Mapping"), and
        unset when registering [`collections.abc.Sequence`](../library/collections.abc.html#collections.abc.Sequence "collections.abc.Sequence").

        Note

        [`Py_TPFLAGS_MAPPING`](#c.Py_TPFLAGS_MAPPING "Py_TPFLAGS_MAPPING") and [`Py_TPFLAGS_SEQUENCE`](#c.Py_TPFLAGS_SEQUENCE "Py_TPFLAGS_SEQUENCE") are
        mutually exclusive; it is an error to enable both flags simultaneously.

        **Inheritance:**

        This flag is inherited by types that do not already set
        [`Py_TPFLAGS_SEQUENCE`](#c.Py_TPFLAGS_SEQUENCE "Py_TPFLAGS_SEQUENCE").

        See also

        [**PEP 634**](https://peps.python.org/pep-0634/) â Structural Pattern Matching: Specification

        Added in version 3.10.

    Py\_TPFLAGS\_SEQUENCE[Â¶](#c.Py_TPFLAGS_SEQUENCE "Link to this definition")
    :   This bit indicates that instances of the class may match sequence patterns
        when used as the subject of a [`match`](../reference/compound_stmts.html#match) block. It is automatically
        set when registering or subclassing [`collections.abc.Sequence`](../library/collections.abc.html#collections.abc.Sequence "collections.abc.Sequence"), and
        unset when registering [`collections.abc.Mapping`](../library/collections.abc.html#collections.abc.Mapping "collections.abc.Mapping").

        Note

        [`Py_TPFLAGS_MAPPING`](#c.Py_TPFLAGS_MAPPING "Py_TPFLAGS_MAPPING") and [`Py_TPFLAGS_SEQUENCE`](#c.Py_TPFLAGS_SEQUENCE "Py_TPFLAGS_SEQUENCE") are
        mutually exclusive; it is an error to enable both flags simultaneously.

        **Inheritance:**

        This flag is inherited by types that do not already set
        [`Py_TPFLAGS_MAPPING`](#c.Py_TPFLAGS_MAPPING "Py_TPFLAGS_MAPPING").

        See also

        [**PEP 634**](https://peps.python.org/pep-0634/) â Structural Pattern Matching: Specification

        Added in version 3.10.

    Py\_TPFLAGS\_VALID\_VERSION\_TAG[Â¶](#c.Py_TPFLAGS_VALID_VERSION_TAG "Link to this definition")
    :   Internal. Do not set or unset this flag.
        To indicate that a class has changed call [`PyType_Modified()`](type.html#c.PyType_Modified "PyType_Modified")

        Warning

        This flag is present in header files, but is not be used.
        It will be removed in a future version of CPython

    Py\_TPFLAGS\_HAVE\_VERSION\_TAG[Â¶](#c.Py_TPFLAGS_HAVE_VERSION_TAG "Link to this definition")
    :   This is a [soft deprecated](../glossary.html#term-soft-deprecated) macro that does nothing.
        Historically, this would indicate that the
        [`tp_version_tag`](#c.PyTypeObject.tp_version_tag "PyTypeObject.tp_version_tag") field was available and
        initialized.

    Py\_TPFLAGS\_INLINE\_VALUES[Â¶](#c.Py_TPFLAGS_INLINE_VALUES "Link to this definition")
    :   This bit indicates that instances of this type will have an âinline valuesâ
        array (containing the objectâs attributes) placed directly after the end
        of the object.

        This requires that [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") is set.

        **Inheritance:**

        This flag is not inherited.

        Added in version 3.13.

    Py\_TPFLAGS\_IS\_ABSTRACT[Â¶](#c.Py_TPFLAGS_IS_ABSTRACT "Link to this definition")
    :   This bit indicates that this is an abstract type and therefore cannot
        be instantiated.

        **Inheritance:**

        This flag is not inherited.

        See also

        [`abc`](../library/abc.html#module-abc "abc: Abstract base classes according to :pep:`3119`.")

    Py\_TPFLAGS\_HAVE\_STACKLESS\_EXTENSION[Â¶](#c.Py_TPFLAGS_HAVE_STACKLESS_EXTENSION "Link to this definition")
    :   Internal. Do not set or unset this flag.
        Historically, this was a reserved flag for use in Stackless Python.

        Warning

        This flag is present in header files, but is not be used.
        This may be removed in a future version of CPython.

const char \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_doc[Â¶](#c.PyTypeObject.tp_doc "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_doc` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a NUL-terminated C string giving the docstring for this
    type object. This is exposed as the [`__doc__`](../reference/datamodel.html#type.__doc__ "type.__doc__") attribute on the
    type and instances of the type.

    **Inheritance:**

    This field is *not* inherited by subtypes.

[traverseproc](gcsupport.html#c.traverseproc "traverseproc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_traverse[Â¶](#c.PyTypeObject.tp_traverse "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_traverse` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a traversal function for the garbage collector. This is
    only used if the [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag bit is set. The signature is:

    ```
    int tp_traverse(PyObject *self, visitproc visit, void *arg);
    ```

    More information about Pythonâs garbage collection scheme can be found
    in section [Supporting Cyclic Garbage Collection](gcsupport.html#supporting-cycle-detection).

    The [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") pointer is used by the garbage collector to detect
    reference cycles. A typical implementation of a `tp_traverse` function
    simply calls [`Py_VISIT()`](gcsupport.html#c.Py_VISIT "Py_VISIT") on each of the instanceâs members that are Python
    objects that the instance owns. For example, this is function `local_traverse()` from the
    `_thread` extension module:

    ```
    static int
    local_traverse(PyObject *op, visitproc visit, void *arg)
    {
        localobject *self = (localobject *) op;
        Py_VISIT(self->args);
        Py_VISIT(self->kw);
        Py_VISIT(self->dict);
        return 0;
    }
    ```

    Note that [`Py_VISIT()`](gcsupport.html#c.Py_VISIT "Py_VISIT") is called only on those members that can participate
    in reference cycles. Although there is also a `self->key` member, it can only
    be `NULL` or a Python string and therefore cannot be part of a reference cycle.

    On the other hand, even if you know a member can never be part of a cycle, as a
    debugging aid you may want to visit it anyway just so the [`gc`](../library/gc.html#module-gc "gc: Interface to the cycle-detecting garbage collector.") moduleâs
    [`get_referents()`](../library/gc.html#gc.get_referents "gc.get_referents") function will include it.

    Heap types ([`Py_TPFLAGS_HEAPTYPE`](#c.Py_TPFLAGS_HEAPTYPE "Py_TPFLAGS_HEAPTYPE")) must visit their type with:

    ```
    Py_VISIT(Py_TYPE(self));
    ```

    It is only needed since Python 3.9. To support Python 3.8 and older, this
    line must be conditional:

    ```
    #if PY_VERSION_HEX >= 0x03090000
        Py_VISIT(Py_TYPE(self));
    #endif
    ```

    If the [`Py_TPFLAGS_MANAGED_DICT`](#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT") bit is set in the
    [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field, the traverse function must call
    [`PyObject_VisitManagedDict()`](object.html#c.PyObject_VisitManagedDict "PyObject_VisitManagedDict") like this:

    ```
    PyObject_VisitManagedDict((PyObject*)self, visit, arg);
    ```

    Warning

    When implementing [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse"), only the
    members that the instance *owns* (by having [strong references](../glossary.html#term-strong-reference) to them) must be
    visited. For instance, if an object supports weak references via the
    [`tp_weaklist`](#c.PyTypeObject.tp_weaklist "PyTypeObject.tp_weaklist") slot, the pointer supporting
    the linked list (what *tp\_weaklist* points to) must **not** be
    visited as the instance does not directly own the weak references to itself
    (the weakreference list is there to support the weak reference machinery,
    but the instance has no strong reference to the elements inside it, as they
    are allowed to be removed even if the instance is still alive).

    Warning

    The traversal function must not have any side effects. It must not
    modify the reference counts of any Python objects nor create or destroy
    any Python objects.

    Note that [`Py_VISIT()`](gcsupport.html#c.Py_VISIT "Py_VISIT") requires the *visit* and *arg* parameters to
    `local_traverse()` to have these specific names; donât name them just
    anything.

    Instances of [heap-allocated types](#heap-types) hold a reference to
    their type. Their traversal function must therefore either visit
    [`Py_TYPE(self)`](structures.html#c.Py_TYPE "Py_TYPE"), or delegate this responsibility by
    calling `tp_traverse` of another heap-allocated type (such as a
    heap-allocated superclass).
    If they do not, the type object may not be garbage-collected.

    Note

    The [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") function can be called from any
    thread.

    Changed in version 3.9: Heap-allocated types are expected to visit `Py_TYPE(self)` in
    `tp_traverse`. In earlier versions of Python, due to
    [bug 40217](https://bugs.python.org/issue40217), doing this
    may lead to crashes in subclasses.

    **Inheritance:**

    Group: [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC"), [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse"), [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")

    This field is inherited by subtypes together with [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") and the
    [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag bit: the flag bit, [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse"), and
    `tp_clear` are all inherited from the base type if they are all zero in
    the subtype.

[inquiry](gcsupport.html#c.inquiry "inquiry") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_clear[Â¶](#c.PyTypeObject.tp_clear "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_clear` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a clear function. The signature is:

    ```
    int tp_clear(PyObject *);
    ```

    The purpose of this function is to break reference cycles that are causing a
    [cyclic isolate](../glossary.html#term-cyclic-isolate) so that the objects can be safely destroyed. A
    cleared object is a partially destroyed object; the object is not obligated
    to satisfy design invariants held during normal use.

    `tp_clear` does not need to delete references to objects that
    canât participate in reference cycles, such as Python strings or Python
    integers. However, it may be convenient to clear all references, and write
    the typeâs [`tp_dealloc`](#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc") function to invoke
    `tp_clear` to avoid code duplication. (Beware that
    `tp_clear` might have already been called. Prefer calling
    idempotent functions like [`Py_CLEAR()`](refcounting.html#c.Py_CLEAR "Py_CLEAR").)

    Any non-trivial cleanup should be performed in
    [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") instead of `tp_clear`.

    Note

    If `tp_clear` fails to break a reference cycle then the
    objects in the [cyclic isolate](../glossary.html#term-cyclic-isolate) may remain indefinitely
    uncollectable (âleakâ). See [`gc.garbage`](../library/gc.html#gc.garbage "gc.garbage").

    Note

    Referents (direct and indirect) might have already been cleared; they are
    not guaranteed to be in a consistent state.

    Note

    The [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") function can be called from any
    thread.

    Note

    An object is not guaranteed to be automatically cleared before its
    destructor ([`tp_dealloc`](#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc")) is called.

    This function differs from the destructor
    ([`tp_dealloc`](#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc")) in the following ways:

    * The purpose of clearing an object is to remove references to other objects
      that might participate in a reference cycle. The purpose of the
      destructor, on the other hand, is a superset: it must release *all*
      resources it owns, including references to objects that cannot participate
      in a reference cycle (e.g., integers) as well as the objectâs own memory
      (by calling [`tp_free`](#c.PyTypeObject.tp_free "PyTypeObject.tp_free")).
    * When `tp_clear` is called, other objects might still hold
      references to the object being cleared. Because of this,
      `tp_clear` must not deallocate the objectâs own memory
      ([`tp_free`](#c.PyTypeObject.tp_free "PyTypeObject.tp_free")). The destructor, on the other hand,
      is only called when no (strong) references exist, and as such, must
      safely destroy the object itself by deallocating it.
    * `tp_clear` might never be automatically called. An objectâs
      destructor, on the other hand, will be automatically called some time
      after the object becomes unreachable (i.e., either there are no references
      to the object or the object is a member of a [cyclic isolate](../glossary.html#term-cyclic-isolate)).

    No guarantees are made about when, if, or how often Python automatically
    clears an object, except:

    * Python will not automatically clear an object if it is reachable, i.e.,
      there is a reference to it and it is not a member of a [cyclic
      isolate](../glossary.html#term-cyclic-isolate).
    * Python will not automatically clear an object if it has not been
      automatically finalized (see [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize")). (If
      the finalizer resurrected the object, the object may or may not be
      automatically finalized again before it is cleared.)
    * If an object is a member of a [cyclic isolate](../glossary.html#term-cyclic-isolate), Python will not
      automatically clear it if any member of the cyclic isolate has not yet
      been automatically finalized ([`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize")).
    * Python will not destroy an object until after any automatic calls to its
      `tp_clear` function have returned. This ensures that the act
      of breaking a reference cycle does not invalidate the `self` pointer
      while `tp_clear` is still executing.
    * Python will not automatically call `tp_clear` multiple times
      concurrently.

    CPython currently only automatically clears objects as needed to break
    reference cycles in a [cyclic isolate](../glossary.html#term-cyclic-isolate), but future versions might
    clear objects regularly before their destruction.

    Taken together, all [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") functions in the
    system must combine to break all reference cycles. This is subtle, and if
    in any doubt supply a `tp_clear` function. For
    example, the tuple type does not implement a
    `tp_clear` function, because itâs possible to prove
    that no reference cycle can be composed entirely of tuples. Therefore the
    `tp_clear` functions of other types are responsible
    for breaking any cycle containing a tuple. This isnât immediately obvious,
    and thereâs rarely a good reason to avoid implementing
    `tp_clear`.

    Implementations of [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") should drop the instanceâs references to
    those of its members that may be Python objects, and set its pointers to those
    members to `NULL`, as in the following example:

    ```
    static int
    local_clear(PyObject *op)
    {
        localobject *self = (localobject *) op;
        Py_CLEAR(self->key);
        Py_CLEAR(self->args);
        Py_CLEAR(self->kw);
        Py_CLEAR(self->dict);
        return 0;
    }
    ```

    The [`Py_CLEAR()`](refcounting.html#c.Py_CLEAR "Py_CLEAR") macro should be used, because clearing references is
    delicate: the reference to the contained object must not be released
    (via [`Py_DECREF()`](refcounting.html#c.Py_DECREF "Py_DECREF")) until
    after the pointer to the contained object is set to `NULL`. This is because
    releasing the reference may cause the contained object to become trash,
    triggering a chain of reclamation activity that may include invoking arbitrary
    Python code (due to finalizers, or weakref callbacks, associated with the
    contained object). If itâs possible for such code to reference *self* again,
    itâs important that the pointer to the contained object be `NULL` at that time,
    so that *self* knows the contained object can no longer be used. The
    `Py_CLEAR()` macro performs the operations in a safe order.

    If the [`Py_TPFLAGS_MANAGED_DICT`](#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT") bit is set in the
    [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field, the clear function must call
    [`PyObject_ClearManagedDict()`](object.html#c.PyObject_ClearManagedDict "PyObject_ClearManagedDict") like this:

    ```
    PyObject_ClearManagedDict((PyObject*)self);
    ```

    More information about Pythonâs garbage collection scheme can be found in
    section [Supporting Cyclic Garbage Collection](gcsupport.html#supporting-cycle-detection).

    **Inheritance:**

    Group: [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC"), [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse"), [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")

    This field is inherited by subtypes together with [`tp_traverse`](#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") and the
    [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag bit: the flag bit, `tp_traverse`, and
    [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") are all inherited from the base type if they are all zero in
    the subtype.

    See also

    [Object Life Cycle](lifecycle.html#life-cycle) for details about how this slot relates to other slots.

[richcmpfunc](#c.richcmpfunc "richcmpfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_richcompare[Â¶](#c.PyTypeObject.tp_richcompare "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_richcompare` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to the rich comparison function, whose signature is:

    ```
    PyObject *tp_richcompare(PyObject *self, PyObject *other, int op);
    ```

    The first parameter is guaranteed to be an instance of the type
    that is defined by [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject").

    The function should return the result of the comparison (usually `Py_True`
    or `Py_False`). If the comparison is undefined, it must return
    `Py_NotImplemented`, if another error occurred it must return `NULL` and
    set an exception condition.

    The following constants are defined to be used as the third argument for
    [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare") and for [`PyObject_RichCompare()`](object.html#c.PyObject_RichCompare "PyObject_RichCompare"):

    | Constant | Comparison |
    | --- | --- |
    | Py\_LT[Â¶](#c.Py_LT "Link to this definition") | `<` |
    | Py\_LE[Â¶](#c.Py_LE "Link to this definition") | `<=` |
    | Py\_EQ[Â¶](#c.Py_EQ "Link to this definition") | `==` |
    | Py\_NE[Â¶](#c.Py_NE "Link to this definition") | `!=` |
    | Py\_GT[Â¶](#c.Py_GT "Link to this definition") | `>` |
    | Py\_GE[Â¶](#c.Py_GE "Link to this definition") | `>=` |

    The following macro is defined to ease writing rich comparison functions:

    Py\_RETURN\_RICHCOMPARE(VAL\_A, VAL\_B, op)[Â¶](#c.Py_RETURN_RICHCOMPARE "Link to this definition")
    :   Return `Py_True` or `Py_False` from the function, depending on the
        result of a comparison.
        VAL\_A and VAL\_B must be orderable by C comparison operators (for example,
        they may be C ints or floats). The third argument specifies the requested
        operation, as for [`PyObject_RichCompare()`](object.html#c.PyObject_RichCompare "PyObject_RichCompare").

        The returned value is a new [strong reference](../glossary.html#term-strong-reference).

        On error, sets an exception and returns `NULL` from the function.

        Added in version 3.7.

    **Inheritance:**

    Group: [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash"), [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare")

    This field is inherited by subtypes together with [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash"):
    a subtype inherits [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare") and `tp_hash` when
    the subtypeâs `tp_richcompare` and `tp_hash` are both
    `NULL`.

    **Default:**

    [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type") provides a [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare")
    implementation, which may be inherited. However, if only
    [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash") is defined, not even the inherited function is used
    and instances of the type will not be able to participate in any
    comparisons.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_weaklistoffset[Â¶](#c.PyTypeObject.tp_weaklistoffset "Link to this definition")
:   While this field is still supported, [`Py_TPFLAGS_MANAGED_WEAKREF`](#c.Py_TPFLAGS_MANAGED_WEAKREF "Py_TPFLAGS_MANAGED_WEAKREF")
    should be used instead, if at all possible.

    If the instances of this type are weakly referenceable, this field is greater
    than zero and contains the offset in the instance structure of the weak
    reference list head (ignoring the GC header, if present); this offset is used by
    [`PyObject_ClearWeakRefs()`](weakref.html#c.PyObject_ClearWeakRefs "PyObject_ClearWeakRefs") and the `PyWeakref_*` functions. The
    instance structure needs to include a field of type [PyObject](structures.html#c.PyObject "PyObject")\* which is
    initialized to `NULL`.

    Do not confuse this field with [`tp_weaklist`](#c.PyTypeObject.tp_weaklist "PyTypeObject.tp_weaklist"); that is the list head for
    weak references to the type object itself.

    It is an error to set both the [`Py_TPFLAGS_MANAGED_WEAKREF`](#c.Py_TPFLAGS_MANAGED_WEAKREF "Py_TPFLAGS_MANAGED_WEAKREF") bit and
    [`tp_weaklistoffset`](#c.PyTypeObject.tp_weaklistoffset "PyTypeObject.tp_weaklistoffset").

    **Inheritance:**

    This field is inherited by subtypes, but see the rules listed below. A subtype
    may override this offset; this means that the subtype uses a different weak
    reference list head than the base type. Since the list head is always found via
    [`tp_weaklistoffset`](#c.PyTypeObject.tp_weaklistoffset "PyTypeObject.tp_weaklistoffset"), this should not be a problem.

    **Default:**

    If the [`Py_TPFLAGS_MANAGED_WEAKREF`](#c.Py_TPFLAGS_MANAGED_WEAKREF "Py_TPFLAGS_MANAGED_WEAKREF") bit is set in the
    [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field, then
    [`tp_weaklistoffset`](#c.PyTypeObject.tp_weaklistoffset "PyTypeObject.tp_weaklistoffset") will be set to a negative value,
    to indicate that it is unsafe to use this field.

[getiterfunc](#c.getiterfunc "getiterfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_iter[Â¶](#c.PyTypeObject.tp_iter "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_iter` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function that returns an [iterator](../glossary.html#term-iterator) for the
    object. Its presence normally signals that the instances of this type are
    [iterable](../glossary.html#term-iterable) (although sequences may be iterable without this function).

    This function has the same signature as [`PyObject_GetIter()`](object.html#c.PyObject_GetIter "PyObject_GetIter"):

    ```
    PyObject *tp_iter(PyObject *self);
    ```

    **Inheritance:**

    This field is inherited by subtypes.

[iternextfunc](#c.iternextfunc "iternextfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_iternext[Â¶](#c.PyTypeObject.tp_iternext "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_iternext` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function that returns the next item in an
    [iterator](../glossary.html#term-iterator). The signature is:

    ```
    PyObject *tp_iternext(PyObject *self);
    ```

    When the iterator is exhausted, it must return `NULL`; a [`StopIteration`](../library/exceptions.html#StopIteration "StopIteration")
    exception may or may not be set. When another error occurs, it must return
    `NULL` too. Its presence signals that the instances of this type are
    iterators.

    Iterator types should also define the [`tp_iter`](#c.PyTypeObject.tp_iter "PyTypeObject.tp_iter") function, and that
    function should return the iterator instance itself (not a new iterator
    instance).

    This function has the same signature as [`PyIter_Next()`](iter.html#c.PyIter_Next "PyIter_Next").

    **Inheritance:**

    This field is inherited by subtypes.

struct [PyMethodDef](structures.html#c.PyMethodDef "PyMethodDef") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_methods[Â¶](#c.PyTypeObject.tp_methods "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_methods` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a static `NULL`-terminated array of [`PyMethodDef`](structures.html#c.PyMethodDef "PyMethodDef")
    structures, declaring regular methods of this type.

    For each entry in the array, an entry is added to the typeâs dictionary (see
    [`tp_dict`](#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict") below) containing a method descriptor.

    **Inheritance:**

    This field is not inherited by subtypes (methods are inherited through a
    different mechanism).

struct [PyMemberDef](structures.html#c.PyMemberDef "PyMemberDef") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_members[Â¶](#c.PyTypeObject.tp_members "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_members` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a static `NULL`-terminated array of [`PyMemberDef`](structures.html#c.PyMemberDef "PyMemberDef")
    structures, declaring regular data members (fields or slots) of instances of
    this type.

    For each entry in the array, an entry is added to the typeâs dictionary (see
    [`tp_dict`](#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict") below) containing a member descriptor.

    **Inheritance:**

    This field is not inherited by subtypes (members are inherited through a
    different mechanism).

struct [PyGetSetDef](structures.html#c.PyGetSetDef "PyGetSetDef") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_getset[Â¶](#c.PyTypeObject.tp_getset "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_getset` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a static `NULL`-terminated array of [`PyGetSetDef`](structures.html#c.PyGetSetDef "PyGetSetDef")
    structures, declaring computed attributes of instances of this type.

    For each entry in the array, an entry is added to the typeâs dictionary (see
    [`tp_dict`](#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict") below) containing a getset descriptor.

    **Inheritance:**

    This field is not inherited by subtypes (computed attributes are inherited
    through a different mechanism).

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_base[Â¶](#c.PyTypeObject.tp_base "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_base` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a base type from which type properties are inherited. At
    this level, only single inheritance is supported; multiple inheritance require
    dynamically creating a type object by calling the metatype.

    Note

    Slot initialization is subject to the rules of initializing globals.
    C99 requires the initializers to be âaddress constantsâ. Function
    designators like [`PyType_GenericNew()`](type.html#c.PyType_GenericNew "PyType_GenericNew"), with implicit conversion
    to a pointer, are valid C99 address constants.

    However, the unary â&â operator applied to a non-static variable
    like [`PyBaseObject_Type`](structures.html#c.PyBaseObject_Type "PyBaseObject_Type") is not required to produce an address
    constant. Compilers may support this (gcc does), MSVC does not.
    Both compilers are strictly standard conforming in this particular
    behavior.

    Consequently, [`tp_base`](#c.PyTypeObject.tp_base "PyTypeObject.tp_base") should be set in
    the extension moduleâs init function.

    **Inheritance:**

    This field is not inherited by subtypes (obviously).

    **Default:**

    This field defaults to `&PyBaseObject_Type` (which to Python
    programmers is known as the type [`object`](../library/functions.html#object "object")).

[PyObject](structures.html#c.PyObject "PyObject") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_dict[Â¶](#c.PyTypeObject.tp_dict "Link to this definition")
:   The typeâs dictionary is stored here by [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready").

    This field should normally be initialized to `NULL` before PyType\_Ready is
    called; it may also be initialized to a dictionary containing initial attributes
    for the type. Once [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") has initialized the type, extra
    attributes for the type may be added to this dictionary only if they donât
    correspond to overloaded operations (like [`__add__()`](../reference/datamodel.html#object.__add__ "object.__add__")). Once
    initialization for the type has finished, this field should be
    treated as read-only.

    Some types may not store their dictionary in this slot.
    Use [`PyType_GetDict()`](type.html#c.PyType_GetDict "PyType_GetDict") to retrieve the dictionary for an arbitrary
    type.

    Changed in version 3.12: Internals detail: For static builtin types, this is always `NULL`.
    Instead, the dict for such types is stored on `PyInterpreterState`.
    Use [`PyType_GetDict()`](type.html#c.PyType_GetDict "PyType_GetDict") to get the dict for an arbitrary type.

    **Inheritance:**

    This field is not inherited by subtypes (though the attributes defined in here
    are inherited through a different mechanism).

    **Default:**

    If this field is `NULL`, [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") will assign a new
    dictionary to it.

    Warning

    It is not safe to use [`PyDict_SetItem()`](dict.html#c.PyDict_SetItem "PyDict_SetItem") on or otherwise modify
    [`tp_dict`](#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict") with the dictionary C-API.

[descrgetfunc](#c.descrgetfunc "descrgetfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_descr\_get[Â¶](#c.PyTypeObject.tp_descr_get "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_descr_get` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a âdescriptor getâ function.

    The function signature is:

    ```
    PyObject * tp_descr_get(PyObject *self, PyObject *obj, PyObject *type);
    ```

    **Inheritance:**

    This field is inherited by subtypes.

[descrsetfunc](#c.descrsetfunc "descrsetfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_descr\_set[Â¶](#c.PyTypeObject.tp_descr_set "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_descr_set` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function for setting and deleting
    a descriptorâs value.

    The function signature is:

    ```
    int tp_descr_set(PyObject *self, PyObject *obj, PyObject *value);
    ```

    The *value* argument is set to `NULL` to delete the value.

    **Inheritance:**

    This field is inherited by subtypes.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_dictoffset[Â¶](#c.PyTypeObject.tp_dictoffset "Link to this definition")
:   While this field is still supported, [`Py_TPFLAGS_MANAGED_DICT`](#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT") should be
    used instead, if at all possible.

    If the instances of this type have a dictionary containing instance variables,
    this field is non-zero and contains the offset in the instances of the type of
    the instance variable dictionary; this offset is used by
    [`PyObject_GenericGetAttr()`](object.html#c.PyObject_GenericGetAttr "PyObject_GenericGetAttr").

    Do not confuse this field with [`tp_dict`](#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict"); that is the dictionary for
    attributes of the type object itself.

    The value specifies the offset of the dictionary from the start of the instance structure.

    The [`tp_dictoffset`](#c.PyTypeObject.tp_dictoffset "PyTypeObject.tp_dictoffset") should be regarded as write-only.
    To get the pointer to the dictionary call [`PyObject_GenericGetDict()`](object.html#c.PyObject_GenericGetDict "PyObject_GenericGetDict").
    Calling `PyObject_GenericGetDict()` may need to allocate memory for the
    dictionary, so it is may be more efficient to call [`PyObject_GetAttr()`](object.html#c.PyObject_GetAttr "PyObject_GetAttr")
    when accessing an attribute on the object.

    It is an error to set both the [`Py_TPFLAGS_MANAGED_DICT`](#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT") bit and
    [`tp_dictoffset`](#c.PyTypeObject.tp_dictoffset "PyTypeObject.tp_dictoffset").

    **Inheritance:**

    This field is inherited by subtypes. A subtype should not override this offset;
    doing so could be unsafe, if C code tries to access the dictionary at the
    previous offset.
    To properly support inheritance, use [`Py_TPFLAGS_MANAGED_DICT`](#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT").

    **Default:**

    This slot has no default. For [static types](#static-types), if the
    field is `NULL` then no [`__dict__`](../reference/datamodel.html#object.__dict__ "object.__dict__") gets created for instances.

    If the [`Py_TPFLAGS_MANAGED_DICT`](#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT") bit is set in the
    [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field, then
    [`tp_dictoffset`](#c.PyTypeObject.tp_dictoffset "PyTypeObject.tp_dictoffset") will be set to `-1`, to indicate
    that it is unsafe to use this field.

[initproc](#c.initproc "initproc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_init[Â¶](#c.PyTypeObject.tp_init "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_init` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to an instance initialization function.

    This function corresponds to the [`__init__()`](../reference/datamodel.html#object.__init__ "object.__init__") method of classes. Like
    `__init__()`, it is possible to create an instance without calling
    `__init__()`, and it is possible to reinitialize an instance by calling its
    `__init__()` method again.

    The function signature is:

    ```
    int tp_init(PyObject *self, PyObject *args, PyObject *kwds);
    ```

    The self argument is the instance to be initialized; the *args* and *kwds*
    arguments represent positional and keyword arguments of the call to
    [`__init__()`](../reference/datamodel.html#object.__init__ "object.__init__").

    The [`tp_init`](#c.PyTypeObject.tp_init "PyTypeObject.tp_init") function, if not `NULL`, is called when an instance is
    created normally by calling its type, after the typeâs [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") function
    has returned an instance of the type. If the `tp_new` function returns an
    instance of some other type that is not a subtype of the original type, no
    `tp_init` function is called; if `tp_new` returns an instance of a
    subtype of the original type, the subtypeâs `tp_init` is called.

    Returns `0` on success, `-1` and sets an exception on error.

    **Inheritance:**

    This field is inherited by subtypes.

    **Default:**

    For [static types](#static-types) this field does not have a default.

[allocfunc](#c.allocfunc "allocfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_alloc[Â¶](#c.PyTypeObject.tp_alloc "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_alloc` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to an instance allocation function.

    The function signature is:

    ```
    PyObject *tp_alloc(PyTypeObject *self, Py_ssize_t nitems);
    ```

    **Inheritance:**

    Static subtypes inherit this slot, which will be
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") if inherited from [`object`](../library/functions.html#object "object").

    [Heap subtypes](#heap-types) do not inherit this slot.

    **Default:**

    For heap subtypes, this field is always set to
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc").

    For static subtypes, this slot is inherited (see above).

[newfunc](#c.newfunc "newfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_new[Â¶](#c.PyTypeObject.tp_new "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_new` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to an instance creation function.

    The function signature is:

    ```
    PyObject *tp_new(PyTypeObject *subtype, PyObject *args, PyObject *kwds);
    ```

    The *subtype* argument is the type of the object being created; the *args* and
    *kwds* arguments represent positional and keyword arguments of the call to the
    type. Note that *subtype* doesnât have to equal the type whose [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new")
    function is called; it may be a subtype of that type (but not an unrelated
    type).

    The [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") function should call `subtype->tp_alloc(subtype, nitems)`
    to allocate space for the object, and then do only as much further
    initialization as is absolutely necessary. Initialization that can safely be
    ignored or repeated should be placed in the [`tp_init`](#c.PyTypeObject.tp_init "PyTypeObject.tp_init") handler. A good
    rule of thumb is that for immutable types, all initialization should take place
    in `tp_new`, while for mutable types, most initialization should be
    deferred to `tp_init`.

    Set the [`Py_TPFLAGS_DISALLOW_INSTANTIATION`](#c.Py_TPFLAGS_DISALLOW_INSTANTIATION "Py_TPFLAGS_DISALLOW_INSTANTIATION") flag to disallow creating
    instances of the type in Python.

    **Inheritance:**

    This field is inherited by subtypes, except it is not inherited by
    [static types](#static-types) whose [`tp_base`](#c.PyTypeObject.tp_base "PyTypeObject.tp_base")
    is `NULL` or `&PyBaseObject_Type`.

    **Default:**

    For [static types](#static-types) this field has no default.
    This means if the slot is defined as `NULL`, the type cannot be called
    to create new instances; presumably there is some other way to create
    instances, like a factory function.

[freefunc](#c.freefunc "freefunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_free[Â¶](#c.PyTypeObject.tp_free "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_free` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to an instance deallocation function. Its signature is:

    ```
    void tp_free(void *self);
    ```

    This function must free the memory allocated by
    [`tp_alloc`](#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc").

    **Inheritance:**

    Static subtypes inherit this slot, which will be [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") if
    inherited from [`object`](../library/functions.html#object "object"). Exception: If the type supports garbage
    collection (i.e., the [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag is set in
    [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags")) and it would inherit
    `PyObject_Free()`, then this slot is not inherited but instead defaults
    to [`PyObject_GC_Del()`](gcsupport.html#c.PyObject_GC_Del "PyObject_GC_Del").

    [Heap subtypes](#heap-types) do not inherit this slot.

    **Default:**

    For [heap subtypes](#heap-types), this slot defaults to a deallocator suitable to match
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") and the value of the
    [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag.

    For static subtypes, this slot is inherited (see above).

[inquiry](gcsupport.html#c.inquiry "inquiry") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_is\_gc[Â¶](#c.PyTypeObject.tp_is_gc "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_is_gc` is part of the [Stable ABI](stable.html#stable).*

    An optional pointer to a function called by the garbage collector.

    The garbage collector needs to know whether a particular object is collectible
    or not. Normally, it is sufficient to look at the objectâs typeâs
    [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field, and check the [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag bit. But
    some types have a mixture of statically and dynamically allocated instances, and
    the statically allocated instances are not collectible. Such types should
    define this function; it should return `1` for a collectible instance, and
    `0` for a non-collectible instance. The signature is:

    ```
    int tp_is_gc(PyObject *self);
    ```

    (The only example of this are types themselves. The metatype,
    [`PyType_Type`](type.html#c.PyType_Type "PyType_Type"), defines this function to distinguish between statically
    and [dynamically allocated types](#heap-types).)

    **Inheritance:**

    This field is inherited by subtypes.

    **Default:**

    This slot has no default. If this field is `NULL`,
    [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") is used as the functional equivalent.

[PyObject](structures.html#c.PyObject "PyObject") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_bases[Â¶](#c.PyTypeObject.tp_bases "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_bases` is part of the [Stable ABI](stable.html#stable).*

    Tuple of base types.

    This field should be set to `NULL` and treated as read-only.
    Python will fill it in when the type is [`initialized`](type.html#c.PyType_Ready "PyType_Ready").

    For dynamically created classes, the [`Py_tp_bases`](#c.Py_tp_bases "Py_tp_bases")
    [`slot`](type.html#c.PyType_Slot "PyType_Slot") can be used instead of the *bases* argument
    of [`PyType_FromSpecWithBases()`](type.html#c.PyType_FromSpecWithBases "PyType_FromSpecWithBases").
    The argument form is preferred.

    Warning

    Multiple inheritance does not work well for statically defined types.
    If you set `tp_bases` to a tuple, Python will not raise an error,
    but some slots will only be inherited from the first base.

    **Inheritance:**

    This field is not inherited.

[PyObject](structures.html#c.PyObject "PyObject") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_mro[Â¶](#c.PyTypeObject.tp_mro "Link to this definition")
:   Tuple containing the expanded set of base types, starting with the type itself
    and ending with [`object`](../library/functions.html#object "object"), in Method Resolution Order.

    This field should be set to `NULL` and treated as read-only.
    Python will fill it in when the type is [`initialized`](type.html#c.PyType_Ready "PyType_Ready").

    **Inheritance:**

    This field is not inherited; it is calculated fresh by
    [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready").

[PyObject](structures.html#c.PyObject "PyObject") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_cache[Â¶](#c.PyTypeObject.tp_cache "Link to this definition")
:   Unused. Internal use only.

    **Inheritance:**

    This field is not inherited.

void \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_subclasses[Â¶](#c.PyTypeObject.tp_subclasses "Link to this definition")
:   A collection of subclasses. Internal use only. May be an invalid pointer.

    To get a list of subclasses, call the Python method
    [`__subclasses__()`](../reference/datamodel.html#type.__subclasses__ "type.__subclasses__").

    Changed in version 3.12: For some types, this field does not hold a valid [PyObject](structures.html#c.PyObject "PyObject")\*.
    The type was changed to void\* to indicate this.

    **Inheritance:**

    This field is not inherited.

[PyObject](structures.html#c.PyObject "PyObject") \*[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_weaklist[Â¶](#c.PyTypeObject.tp_weaklist "Link to this definition")
:   Weak reference list head, for weak references to this type object. Not
    inherited. Internal use only.

    Changed in version 3.12: Internals detail: For the static builtin types this is always `NULL`,
    even if weakrefs are added. Instead, the weakrefs for each are stored
    on `PyInterpreterState`. Use the public C-API or the internal
    `_PyObject_GET_WEAKREFS_LISTPTR()` macro to avoid the distinction.

    **Inheritance:**

    This field is not inherited.

[destructor](#c.destructor "destructor") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_del[Â¶](#c.PyTypeObject.tp_del "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_del` is part of the [Stable ABI](stable.html#stable).*

    This field is deprecated. Use [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") instead.

unsigned int [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_version\_tag[Â¶](#c.PyTypeObject.tp_version_tag "Link to this definition")
:   Used to index into the method cache. Internal use only.

    **Inheritance:**

    This field is not inherited.

[destructor](#c.destructor "destructor") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_finalize[Â¶](#c.PyTypeObject.tp_finalize "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_finalize` is part of the [Stable ABI](stable.html#stable) since version 3.5.*

    An optional pointer to an instance finalization function. This is the C
    implementation of the [`__del__()`](../reference/datamodel.html#object.__del__ "object.__del__") special method. Its signature
    is:

    ```
    void tp_finalize(PyObject *self);
    ```

    The primary purpose of finalization is to perform any non-trivial cleanup
    that must be performed before the object is destroyed, while the object and
    any other objects it directly or indirectly references are still in a
    consistent state. The finalizer is allowed to execute
    arbitrary Python code.

    Before Python automatically finalizes an object, some of the objectâs direct
    or indirect referents might have themselves been automatically finalized.
    However, none of the referents will have been automatically cleared
    ([`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")) yet.

    Other non-finalized objects might still be using a finalized object, so the
    finalizer must leave the object in a sane state (e.g., invariants are still
    met).

    Note

    After Python automatically finalizes an object, Python might start
    automatically clearing ([`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")) the object
    and its referents (direct and indirect). Cleared objects are not
    guaranteed to be in a consistent state; a finalized object must be able
    to tolerate cleared referents.

    Note

    An object is not guaranteed to be automatically finalized before its
    destructor ([`tp_dealloc`](#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc")) is called. It is
    recommended to call [`PyObject_CallFinalizerFromDealloc()`](lifecycle.html#c.PyObject_CallFinalizerFromDealloc "PyObject_CallFinalizerFromDealloc") at the
    beginning of `tp_dealloc` to guarantee that the object is
    always finalized before destruction.

    Note

    The [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") function can be called from any
    thread, although the [GIL](../glossary.html#term-GIL) will be held.

    Note

    The `tp_finalize` function can be called during shutdown,
    after some global variables have been deleted. See the documentation of
    the [`__del__()`](../reference/datamodel.html#object.__del__ "object.__del__") method for details.

    When Python finalizes an object, it behaves like the following algorithm:

    1. Python might mark the object as *finalized*. Currently, Python always
       marks objects whose type supports garbage collection (i.e., the
       [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag is set in
       [`tp_flags`](#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags")) and never marks other types of
       objects; this might change in a future version.
    2. If the object is not marked as *finalized* and its
       `tp_finalize` finalizer function is non-`NULL`, the
       finalizer function is called.
    3. If the finalizer function was called and the finalizer made the object
       reachable (i.e., there is a reference to the object and it is not a
       member of a [cyclic isolate](../glossary.html#term-cyclic-isolate)), then the finalizer is said to have
       *resurrected* the object. It is unspecified whether the finalizer can
       also resurrect the object by adding a new reference to the object that
       does not make it reachable, i.e., the object is (still) a member of a
       cyclic isolate.
    4. If the finalizer resurrected the object, the objectâs pending destruction
       is canceled and the objectâs *finalized* mark might be removed if
       present. Currently, Python never removes the *finalized* mark; this
       might change in a future version.

    *Automatic finalization* refers to any finalization performed by Python
    except via calls to [`PyObject_CallFinalizer()`](lifecycle.html#c.PyObject_CallFinalizer "PyObject_CallFinalizer") or
    [`PyObject_CallFinalizerFromDealloc()`](lifecycle.html#c.PyObject_CallFinalizerFromDealloc "PyObject_CallFinalizerFromDealloc"). No guarantees are made about
    when, if, or how often an object is automatically finalized, except:

    * Python will not automatically finalize an object if it is reachable, i.e.,
      there is a reference to it and it is not a member of a [cyclic
      isolate](../glossary.html#term-cyclic-isolate).
    * Python will not automatically finalize an object if finalizing it would
      not mark the object as *finalized*. Currently, this applies to objects
      whose type does not support garbage collection, i.e., the
      [`Py_TPFLAGS_HAVE_GC`](#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag is not set. Such objects can still be
      manually finalized by calling [`PyObject_CallFinalizer()`](lifecycle.html#c.PyObject_CallFinalizer "PyObject_CallFinalizer") or
      [`PyObject_CallFinalizerFromDealloc()`](lifecycle.html#c.PyObject_CallFinalizerFromDealloc "PyObject_CallFinalizerFromDealloc").
    * Python will not automatically finalize any two members of a [cyclic
      isolate](../glossary.html#term-cyclic-isolate) concurrently.
    * Python will not automatically finalize an object after it has
      automatically cleared ([`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")) the object.
    * If an object is a member of a [cyclic isolate](../glossary.html#term-cyclic-isolate), Python will not
      automatically finalize it after automatically clearing (see
      [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")) any other member.
    * Python will automatically finalize every member of a [cyclic
      isolate](../glossary.html#term-cyclic-isolate) before it automatically clears (see
      [`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")) any of them.
    * If Python is going to automatically clear an object
      ([`tp_clear`](#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear")), it will automatically finalize the
      object first.

    Python currently only automatically finalizes objects that are members of a
    [cyclic isolate](../glossary.html#term-cyclic-isolate), but future versions might finalize objects regularly
    before their destruction.

    To manually finalize an object, do not call this function directly; call
    [`PyObject_CallFinalizer()`](lifecycle.html#c.PyObject_CallFinalizer "PyObject_CallFinalizer") or
    [`PyObject_CallFinalizerFromDealloc()`](lifecycle.html#c.PyObject_CallFinalizerFromDealloc "PyObject_CallFinalizerFromDealloc") instead.

    [`tp_finalize`](#c.PyTypeObject.tp_finalize "PyTypeObject.tp_finalize") should leave the current exception
    status unchanged. The recommended way to write a non-trivial finalizer is
    to back up the exception at the beginning by calling
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException") and restore the exception at the end by
    calling [`PyErr_SetRaisedException()`](exceptions.html#c.PyErr_SetRaisedException "PyErr_SetRaisedException"). If an exception is encountered
    in the middle of the finalizer, log and clear it with
    [`PyErr_WriteUnraisable()`](exceptions.html#c.PyErr_WriteUnraisable "PyErr_WriteUnraisable") or [`PyErr_FormatUnraisable()`](exceptions.html#c.PyErr_FormatUnraisable "PyErr_FormatUnraisable"). For
    example:

    ```
    static void
    foo_finalize(PyObject *self)
    {
        // Save the current exception, if any.
        PyObject *exc = PyErr_GetRaisedException();

        // ...

        if (do_something_that_might_raise() != success_indicator) {
            PyErr_WriteUnraisable(self);
            goto done;
        }

    done:
        // Restore the saved exception.  This silently discards any exception
        // raised above, so be sure to call PyErr_WriteUnraisable first if
        // necessary.
        PyErr_SetRaisedException(exc);
    }
    ```

    **Inheritance:**

    This field is inherited by subtypes.

    Added in version 3.4.

    Changed in version 3.8: Before version 3.8 it was necessary to set the
    [`Py_TPFLAGS_HAVE_FINALIZE`](#c.Py_TPFLAGS_HAVE_FINALIZE "Py_TPFLAGS_HAVE_FINALIZE") flags bit in order for this field to be
    used. This is no longer required.

    See also

    * [**PEP 442**](https://peps.python.org/pep-0442/): âSafe object finalizationâ
    * [Object Life Cycle](lifecycle.html#life-cycle) for details about how this slot relates to other
      slots.
    * [`PyObject_CallFinalizer()`](lifecycle.html#c.PyObject_CallFinalizer "PyObject_CallFinalizer")
    * [`PyObject_CallFinalizerFromDealloc()`](lifecycle.html#c.PyObject_CallFinalizerFromDealloc "PyObject_CallFinalizerFromDealloc")

[vectorcallfunc](call.html#c.vectorcallfunc "vectorcallfunc") [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_vectorcall[Â¶](#c.PyTypeObject.tp_vectorcall "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_tp_vectorcall` is part of the [Stable ABI](stable.html#stable) since version 3.14.*

    A [vectorcall function](call.html#vectorcall) to use for calls of this type
    object (rather than instances).
    In other words, `tp_vectorcall` can be used to optimize `type.__call__`,
    which typically returns a new instance of *type*.

    As with any vectorcall function, if `tp_vectorcall` is `NULL`,
    the *tp\_call* protocol (`Py_TYPE(type)->tp_call`) is used instead.

    Note

    The [vectorcall protocol](call.html#vectorcall) requires that the vectorcall
    function has the same behavior as the corresponding `tp_call`.
    This means that `type->tp_vectorcall` must match the behavior of
    `Py_TYPE(type)->tp_call`.

    Specifically, if *type* uses the default metaclass,
    `type->tp_vectorcall` must behave the same as
    [PyType\_Type](type.html#c.PyType_Type "PyType_Type")->tp\_call, which:

    * calls `type->tp_new`,
    * if the result is a subclass of *type*, calls `type->tp_init`
      on the result of `tp_new`, and
    * returns the result of `tp_new`.

    Typically, `tp_vectorcall` is overridden to optimize this process
    for specific [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new") and
    [`tp_init`](#c.PyTypeObject.tp_init "PyTypeObject.tp_init").
    When doing this for user-subclassable types, note that both can be
    overridden (using [`__new__()`](../reference/datamodel.html#object.__new__ "object.__new__") and
    [`__init__()`](../reference/datamodel.html#object.__init__ "object.__init__"), respectively).

    **Inheritance:**

    This field is never inherited.

    Added in version 3.9: (the field exists since 3.8 but itâs only used since 3.9)

unsigned char [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject").tp\_watched[Â¶](#c.PyTypeObject.tp_watched "Link to this definition")
:   Internal. Do not use.

    Added in version 3.12.

## Static Types[Â¶](#static-types "Link to this heading")

Traditionally, types defined in C code are *static*, that is,
a static [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") structure is defined directly in code
and initialized using [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready").

This results in types that are limited relative to types defined in Python:

* Static types are limited to one base, i.e. they cannot use multiple
  inheritance.
* Static type objects (but not necessarily their instances) are immutable.
  It is not possible to add or modify the type objectâs attributes from Python.
* Static type objects are shared across
  [sub-interpreters](subinterpreters.html#sub-interpreter-support), so they should not
  include any subinterpreter-specific state.

Also, since [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") is only part of the [Limited API](stable.html#limited-c-api) as an opaque struct, any extension modules using static types must be
compiled for a specific Python minor version.

## Heap Types[Â¶](#heap-types "Link to this heading")

An alternative to [static types](#static-types) is *heap-allocated types*,
or *heap types* for short, which correspond closely to classes created by
Pythonâs `class` statement. Heap types have the [`Py_TPFLAGS_HEAPTYPE`](#c.Py_TPFLAGS_HEAPTYPE "Py_TPFLAGS_HEAPTYPE")
flag set.

This is done by filling a [`PyType_Spec`](type.html#c.PyType_Spec "PyType_Spec") structure and calling
[`PyType_FromSpec()`](type.html#c.PyType_FromSpec "PyType_FromSpec"), [`PyType_FromSpecWithBases()`](type.html#c.PyType_FromSpecWithBases "PyType_FromSpecWithBases"),
[`PyType_FromModuleAndSpec()`](type.html#c.PyType_FromModuleAndSpec "PyType_FromModuleAndSpec"), or [`PyType_FromMetaclass()`](type.html#c.PyType_FromMetaclass "PyType_FromMetaclass").

## Number Object Structures[Â¶](#number-object-structures "Link to this heading")

type PyNumberMethods[Â¶](#c.PyNumberMethods "Link to this definition")
:   This structure holds pointers to the functions which an object uses to
    implement the number protocol. Each function is used by the function of
    similar name documented in the [Number Protocol](number.html#number) section.

    Here is the structure definition:

    ```
    typedef struct {
         binaryfunc nb_add;
         binaryfunc nb_subtract;
         binaryfunc nb_multiply;
         binaryfunc nb_remainder;
         binaryfunc nb_divmod;
         ternaryfunc nb_power;
         unaryfunc nb_negative;
         unaryfunc nb_positive;
         unaryfunc nb_absolute;
         inquiry nb_bool;
         unaryfunc nb_invert;
         binaryfunc nb_lshift;
         binaryfunc nb_rshift;
         binaryfunc nb_and;
         binaryfunc nb_xor;
         binaryfunc nb_or;
         unaryfunc nb_int;
         void *nb_reserved;
         unaryfunc nb_float;

         binaryfunc nb_inplace_add;
         binaryfunc nb_inplace_subtract;
         binaryfunc nb_inplace_multiply;
         binaryfunc nb_inplace_remainder;
         ternaryfunc nb_inplace_power;
         binaryfunc nb_inplace_lshift;
         binaryfunc nb_inplace_rshift;
         binaryfunc nb_inplace_and;
         binaryfunc nb_inplace_xor;
         binaryfunc nb_inplace_or;

         binaryfunc nb_floor_divide;
         binaryfunc nb_true_divide;
         binaryfunc nb_inplace_floor_divide;
         binaryfunc nb_inplace_true_divide;

         unaryfunc nb_index;

         binaryfunc nb_matrix_multiply;
         binaryfunc nb_inplace_matrix_multiply;
    } PyNumberMethods;
    ```

    Note

    Binary and ternary functions must check the type of all their operands,
    and implement the necessary conversions (at least one of the operands is
    an instance of the defined type). If the operation is not defined for the
    given operands, binary and ternary functions must return
    `Py_NotImplemented`, if another error occurred they must return `NULL`
    and set an exception.

    Note

    The [`nb_reserved`](#c.PyNumberMethods.nb_reserved "PyNumberMethods.nb_reserved") field should always be `NULL`. It
    was previously called `nb_long`, and was renamed in
    Python 3.0.1.

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_add[Â¶](#c.PyNumberMethods.nb_add "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_add` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_subtract[Â¶](#c.PyNumberMethods.nb_subtract "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_subtract` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_multiply[Â¶](#c.PyNumberMethods.nb_multiply "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_multiply` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_remainder[Â¶](#c.PyNumberMethods.nb_remainder "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_remainder` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_divmod[Â¶](#c.PyNumberMethods.nb_divmod "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_divmod` is part of the [Stable ABI](stable.html#stable).*

[ternaryfunc](#c.ternaryfunc "ternaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_power[Â¶](#c.PyNumberMethods.nb_power "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_power` is part of the [Stable ABI](stable.html#stable).*

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_negative[Â¶](#c.PyNumberMethods.nb_negative "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_negative` is part of the [Stable ABI](stable.html#stable).*

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_positive[Â¶](#c.PyNumberMethods.nb_positive "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_positive` is part of the [Stable ABI](stable.html#stable).*

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_absolute[Â¶](#c.PyNumberMethods.nb_absolute "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_absolute` is part of the [Stable ABI](stable.html#stable).*

[inquiry](gcsupport.html#c.inquiry "inquiry") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_bool[Â¶](#c.PyNumberMethods.nb_bool "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_bool` is part of the [Stable ABI](stable.html#stable).*

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_invert[Â¶](#c.PyNumberMethods.nb_invert "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_invert` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_lshift[Â¶](#c.PyNumberMethods.nb_lshift "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_lshift` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_rshift[Â¶](#c.PyNumberMethods.nb_rshift "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_rshift` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_and[Â¶](#c.PyNumberMethods.nb_and "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_and` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_xor[Â¶](#c.PyNumberMethods.nb_xor "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_xor` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_or[Â¶](#c.PyNumberMethods.nb_or "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_or` is part of the [Stable ABI](stable.html#stable).*

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_int[Â¶](#c.PyNumberMethods.nb_int "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_int` is part of the [Stable ABI](stable.html#stable).*

void \*[PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_reserved[Â¶](#c.PyNumberMethods.nb_reserved "Link to this definition")

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_float[Â¶](#c.PyNumberMethods.nb_float "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_float` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_add[Â¶](#c.PyNumberMethods.nb_inplace_add "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_add` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_subtract[Â¶](#c.PyNumberMethods.nb_inplace_subtract "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_subtract` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_multiply[Â¶](#c.PyNumberMethods.nb_inplace_multiply "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_multiply` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_remainder[Â¶](#c.PyNumberMethods.nb_inplace_remainder "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_remainder` is part of the [Stable ABI](stable.html#stable).*

[ternaryfunc](#c.ternaryfunc "ternaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_power[Â¶](#c.PyNumberMethods.nb_inplace_power "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_power` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_lshift[Â¶](#c.PyNumberMethods.nb_inplace_lshift "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_lshift` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_rshift[Â¶](#c.PyNumberMethods.nb_inplace_rshift "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_rshift` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_and[Â¶](#c.PyNumberMethods.nb_inplace_and "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_and` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_xor[Â¶](#c.PyNumberMethods.nb_inplace_xor "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_xor` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_or[Â¶](#c.PyNumberMethods.nb_inplace_or "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_or` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_floor\_divide[Â¶](#c.PyNumberMethods.nb_floor_divide "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_floor_divide` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_true\_divide[Â¶](#c.PyNumberMethods.nb_true_divide "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_true_divide` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_floor\_divide[Â¶](#c.PyNumberMethods.nb_inplace_floor_divide "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_floor_divide` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_true\_divide[Â¶](#c.PyNumberMethods.nb_inplace_true_divide "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_true_divide` is part of the [Stable ABI](stable.html#stable).*

[unaryfunc](#c.unaryfunc "unaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_index[Â¶](#c.PyNumberMethods.nb_index "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_index` is part of the [Stable ABI](stable.html#stable).*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_matrix\_multiply[Â¶](#c.PyNumberMethods.nb_matrix_multiply "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_matrix_multiply` is part of the [Stable ABI](stable.html#stable) since version 3.5.*

[binaryfunc](#c.binaryfunc "binaryfunc") [PyNumberMethods](#c.PyNumberMethods "PyNumberMethods").nb\_inplace\_matrix\_multiply[Â¶](#c.PyNumberMethods.nb_inplace_matrix_multiply "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_nb_inplace_matrix_multiply` is part of the [Stable ABI](stable.html#stable) since version 3.5.*

## Mapping Object Structures[Â¶](#mapping-object-structures "Link to this heading")

type PyMappingMethods[Â¶](#c.PyMappingMethods "Link to this definition")
:   This structure holds pointers to the functions which an object uses to
    implement the mapping protocol. It has three members:

[lenfunc](#c.lenfunc "lenfunc") [PyMappingMethods](#c.PyMappingMethods "PyMappingMethods").mp\_length[Â¶](#c.PyMappingMethods.mp_length "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_mp_length` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PyMapping_Size()`](mapping.html#c.PyMapping_Size "PyMapping_Size") and
    [`PyObject_Size()`](object.html#c.PyObject_Size "PyObject_Size"), and has the same signature. This slot may be set to
    `NULL` if the object has no defined length.

[binaryfunc](#c.binaryfunc "binaryfunc") [PyMappingMethods](#c.PyMappingMethods "PyMappingMethods").mp\_subscript[Â¶](#c.PyMappingMethods.mp_subscript "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_mp_subscript` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PyObject_GetItem()`](object.html#c.PyObject_GetItem "PyObject_GetItem") and
    [`PySequence_GetSlice()`](sequence.html#c.PySequence_GetSlice "PySequence_GetSlice"), and has the same signature as
    `PyObject_GetItem()`. This slot must be filled for the
    [`PyMapping_Check()`](mapping.html#c.PyMapping_Check "PyMapping_Check") function to return `1`, it can be `NULL`
    otherwise.

[objobjargproc](#c.objobjargproc "objobjargproc") [PyMappingMethods](#c.PyMappingMethods "PyMappingMethods").mp\_ass\_subscript[Â¶](#c.PyMappingMethods.mp_ass_subscript "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_mp_ass_subscript` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PyObject_SetItem()`](object.html#c.PyObject_SetItem "PyObject_SetItem"),
    [`PyObject_DelItem()`](object.html#c.PyObject_DelItem "PyObject_DelItem"), [`PySequence_SetSlice()`](sequence.html#c.PySequence_SetSlice "PySequence_SetSlice") and
    [`PySequence_DelSlice()`](sequence.html#c.PySequence_DelSlice "PySequence_DelSlice"). It has the same signature as
    `PyObject_SetItem()`, but *v* can also be set to `NULL` to delete
    an item. If this slot is `NULL`, the object does not support item
    assignment and deletion.

## Sequence Object Structures[Â¶](#sequence-object-structures "Link to this heading")

type PySequenceMethods[Â¶](#c.PySequenceMethods "Link to this definition")
:   This structure holds pointers to the functions which an object uses to
    implement the sequence protocol.

[lenfunc](#c.lenfunc "lenfunc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_length[Â¶](#c.PySequenceMethods.sq_length "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_length` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_Size()`](sequence.html#c.PySequence_Size "PySequence_Size") and
    [`PyObject_Size()`](object.html#c.PyObject_Size "PyObject_Size"), and has the same signature. It is also used for
    handling negative indices via the [`sq_item`](#c.PySequenceMethods.sq_item "PySequenceMethods.sq_item")
    and the [`sq_ass_item`](#c.PySequenceMethods.sq_ass_item "PySequenceMethods.sq_ass_item") slots.

[binaryfunc](#c.binaryfunc "binaryfunc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_concat[Â¶](#c.PySequenceMethods.sq_concat "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_concat` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_Concat()`](sequence.html#c.PySequence_Concat "PySequence_Concat") and has the same
    signature. It is also used by the `+` operator, after trying the numeric
    addition via the [`nb_add`](#c.PyNumberMethods.nb_add "PyNumberMethods.nb_add") slot.

[ssizeargfunc](#c.ssizeargfunc "ssizeargfunc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_repeat[Â¶](#c.PySequenceMethods.sq_repeat "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_repeat` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_Repeat()`](sequence.html#c.PySequence_Repeat "PySequence_Repeat") and has the same
    signature. It is also used by the `*` operator, after trying numeric
    multiplication via the [`nb_multiply`](#c.PyNumberMethods.nb_multiply "PyNumberMethods.nb_multiply") slot.

[ssizeargfunc](#c.ssizeargfunc "ssizeargfunc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_item[Â¶](#c.PySequenceMethods.sq_item "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_item` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_GetItem()`](sequence.html#c.PySequence_GetItem "PySequence_GetItem") and has the same
    signature. It is also used by [`PyObject_GetItem()`](object.html#c.PyObject_GetItem "PyObject_GetItem"), after trying
    the subscription via the [`mp_subscript`](#c.PyMappingMethods.mp_subscript "PyMappingMethods.mp_subscript") slot.
    This slot must be filled for the [`PySequence_Check()`](sequence.html#c.PySequence_Check "PySequence_Check")
    function to return `1`, it can be `NULL` otherwise.

    Negative indexes are handled as follows: if the [`sq_length`](#c.PySequenceMethods.sq_length "PySequenceMethods.sq_length") slot is
    filled, it is called and the sequence length is used to compute a positive
    index which is passed to [`sq_item`](#c.PySequenceMethods.sq_item "PySequenceMethods.sq_item"). If `sq_length` is `NULL`,
    the index is passed as is to the function.

[ssizeobjargproc](#c.ssizeobjargproc "ssizeobjargproc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_ass\_item[Â¶](#c.PySequenceMethods.sq_ass_item "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_ass_item` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_SetItem()`](sequence.html#c.PySequence_SetItem "PySequence_SetItem") and has the same
    signature. It is also used by [`PyObject_SetItem()`](object.html#c.PyObject_SetItem "PyObject_SetItem") and
    [`PyObject_DelItem()`](object.html#c.PyObject_DelItem "PyObject_DelItem"), after trying the item assignment and deletion
    via the [`mp_ass_subscript`](#c.PyMappingMethods.mp_ass_subscript "PyMappingMethods.mp_ass_subscript") slot.
    This slot may be left to `NULL` if the object does not support
    item assignment and deletion.

[objobjproc](#c.objobjproc "objobjproc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_contains[Â¶](#c.PySequenceMethods.sq_contains "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_contains` is part of the [Stable ABI](stable.html#stable).*

    This function may be used by [`PySequence_Contains()`](sequence.html#c.PySequence_Contains "PySequence_Contains") and has the same
    signature. This slot may be left to `NULL`, in this case
    `PySequence_Contains()` simply traverses the sequence until it
    finds a match.

[binaryfunc](#c.binaryfunc "binaryfunc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_inplace\_concat[Â¶](#c.PySequenceMethods.sq_inplace_concat "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_inplace_concat` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_InPlaceConcat()`](sequence.html#c.PySequence_InPlaceConcat "PySequence_InPlaceConcat") and has the same
    signature. It should modify its first operand, and return it. This slot
    may be left to `NULL`, in this case `PySequence_InPlaceConcat()`
    will fall back to [`PySequence_Concat()`](sequence.html#c.PySequence_Concat "PySequence_Concat"). It is also used by the
    augmented assignment `+=`, after trying numeric in-place addition
    via the [`nb_inplace_add`](#c.PyNumberMethods.nb_inplace_add "PyNumberMethods.nb_inplace_add") slot.

[ssizeargfunc](#c.ssizeargfunc "ssizeargfunc") [PySequenceMethods](#c.PySequenceMethods "PySequenceMethods").sq\_inplace\_repeat[Â¶](#c.PySequenceMethods.sq_inplace_repeat "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_sq_inplace_repeat` is part of the [Stable ABI](stable.html#stable).*

    This function is used by [`PySequence_InPlaceRepeat()`](sequence.html#c.PySequence_InPlaceRepeat "PySequence_InPlaceRepeat") and has the same
    signature. It should modify its first operand, and return it. This slot
    may be left to `NULL`, in this case `PySequence_InPlaceRepeat()`
    will fall back to [`PySequence_Repeat()`](sequence.html#c.PySequence_Repeat "PySequence_Repeat"). It is also used by the
    augmented assignment `*=`, after trying numeric in-place multiplication
    via the [`nb_inplace_multiply`](#c.PyNumberMethods.nb_inplace_multiply "PyNumberMethods.nb_inplace_multiply") slot.

## Buffer Object Structures[Â¶](#buffer-object-structures "Link to this heading")

type PyBufferProcs[Â¶](#c.PyBufferProcs "Link to this definition")
:   This structure holds pointers to the functions required by the
    [Buffer protocol](buffer.html#bufferobjects). The protocol defines how
    an exporter object can expose its internal data to consumer objects.

[getbufferproc](#c.getbufferproc "getbufferproc") [PyBufferProcs](#c.PyBufferProcs "PyBufferProcs").bf\_getbuffer[Â¶](#c.PyBufferProcs.bf_getbuffer "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_bf_getbuffer` is part of the [Stable ABI](stable.html#stable) since version 3.11.*

    The signature of this function is:

    ```
    int (PyObject *exporter, Py_buffer *view, int flags);
    ```

    Handle a request to *exporter* to fill in *view* as specified by *flags*.
    Except for point (3), an implementation of this function MUST take these
    steps:

    1. Check if the request can be met. If not, raise [`BufferError`](../library/exceptions.html#BufferError "BufferError"),
       set view->obj to `NULL` and return `-1`.
    2. Fill in the requested fields.
    3. Increment an internal counter for the number of exports.
    4. Set view->obj to *exporter* and increment view->obj.
    5. Return `0`.

    **Thread safety:**

    In the [free-threaded build](../glossary.html#term-free-threaded-build), implementations must ensure:

    * The export counter increment in step (3) is atomic.
    * The underlying buffer data remains valid and at a stable memory
      location for the lifetime of all exports.
    * For objects that support resizing or reallocation (such as
      [`bytearray`](../library/stdtypes.html#bytearray "bytearray")), the export counter is checked atomically before
      such operations, and [`BufferError`](../library/exceptions.html#BufferError "BufferError") is raised if exports exist.
    * The function is safe to call concurrently from multiple threads.

    See also [Thread safety for memoryview objects](../library/threadsafety.html#thread-safety-memoryview) for the Python-level
    thread safety guarantees of [`memoryview`](../library/stdtypes.html#memoryview "memoryview") objects.

    If *exporter* is part of a chain or tree of buffer providers, two main
    schemes can be used:

    * Re-export: Each member of the tree acts as the exporting object and
      sets view->obj to a new reference to itself.
    * Redirect: The buffer request is redirected to the root object of the
      tree. Here, view->obj will be a new reference to the root
      object.

    The individual fields of *view* are described in section
    [Buffer structure](buffer.html#buffer-structure), the rules how an exporter
    must react to specific requests are in section
    [Buffer request types](buffer.html#buffer-request-types).

    All memory pointed to in the [`Py_buffer`](buffer.html#c.Py_buffer "Py_buffer") structure belongs to
    the exporter and must remain valid until there are no consumers left.
    [`format`](buffer.html#c.Py_buffer.format "Py_buffer.format"), [`shape`](buffer.html#c.Py_buffer.shape "Py_buffer.shape"),
    [`strides`](buffer.html#c.Py_buffer.strides "Py_buffer.strides"), [`suboffsets`](buffer.html#c.Py_buffer.suboffsets "Py_buffer.suboffsets")
    and [`internal`](buffer.html#c.Py_buffer.internal "Py_buffer.internal")
    are read-only for the consumer.

    [`PyBuffer_FillInfo()`](buffer.html#c.PyBuffer_FillInfo "PyBuffer_FillInfo") provides an easy way of exposing a simple
    bytes buffer while dealing correctly with all request types.

    [`PyObject_GetBuffer()`](buffer.html#c.PyObject_GetBuffer "PyObject_GetBuffer") is the interface for the consumer that
    wraps this function.

[releasebufferproc](#c.releasebufferproc "releasebufferproc") [PyBufferProcs](#c.PyBufferProcs "PyBufferProcs").bf\_releasebuffer[Â¶](#c.PyBufferProcs.bf_releasebuffer "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_bf_releasebuffer` is part of the [Stable ABI](stable.html#stable) since version 3.11.*

    The signature of this function is:

    ```
    void (PyObject *exporter, Py_buffer *view);
    ```

    Handle a request to release the resources of the buffer. If no resources
    need to be released, [`PyBufferProcs.bf_releasebuffer`](#c.PyBufferProcs.bf_releasebuffer "PyBufferProcs.bf_releasebuffer") may be
    `NULL`. Otherwise, a standard implementation of this function will take
    these optional steps:

    1. Decrement an internal counter for the number of exports.
    2. If the counter is `0`, free all memory associated with *view*.

    **Thread safety:**

    In the [free-threaded build](../glossary.html#term-free-threaded-build):

    * The export counter decrement in step (1) must be atomic.
    * Resource cleanup when the counter reaches zero must be done atomically,
      as the final release may race with concurrent releases from other
      threads and dellocation must only happen once.

    The exporter MUST use the [`internal`](buffer.html#c.Py_buffer.internal "Py_buffer.internal") field to keep
    track of buffer-specific resources. This field is guaranteed to remain
    constant, while a consumer MAY pass a copy of the original buffer as the
    *view* argument.

    This function MUST NOT decrement view->obj, since that is
    done automatically in [`PyBuffer_Release()`](buffer.html#c.PyBuffer_Release "PyBuffer_Release") (this scheme is
    useful for breaking reference cycles).

    [`PyBuffer_Release()`](buffer.html#c.PyBuffer_Release "PyBuffer_Release") is the interface for the consumer that
    wraps this function.

## Async Object Structures[Â¶](#async-object-structures "Link to this heading")

Added in version 3.5.

type PyAsyncMethods[Â¶](#c.PyAsyncMethods "Link to this definition")
:   This structure holds pointers to the functions required to implement
    [awaitable](../glossary.html#term-awaitable) and [asynchronous iterator](../glossary.html#term-asynchronous-iterator) objects.

    Here is the structure definition:

    ```
    typedef struct {
        unaryfunc am_await;
        unaryfunc am_aiter;
        unaryfunc am_anext;
        sendfunc am_send;
    } PyAsyncMethods;
    ```

[unaryfunc](#c.unaryfunc "unaryfunc") [PyAsyncMethods](#c.PyAsyncMethods "PyAsyncMethods").am\_await[Â¶](#c.PyAsyncMethods.am_await "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_am_await` is part of the [Stable ABI](stable.html#stable) since version 3.5.*

    The signature of this function is:

    ```
    PyObject *am_await(PyObject *self);
    ```

    The returned object must be an [iterator](../glossary.html#term-iterator), i.e. [`PyIter_Check()`](iter.html#c.PyIter_Check "PyIter_Check")
    must return `1` for it.

    This slot may be set to `NULL` if an object is not an [awaitable](../glossary.html#term-awaitable).

[unaryfunc](#c.unaryfunc "unaryfunc") [PyAsyncMethods](#c.PyAsyncMethods "PyAsyncMethods").am\_aiter[Â¶](#c.PyAsyncMethods.am_aiter "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_am_aiter` is part of the [Stable ABI](stable.html#stable) since version 3.5.*

    The signature of this function is:

    ```
    PyObject *am_aiter(PyObject *self);
    ```

    Must return an [asynchronous iterator](../glossary.html#term-asynchronous-iterator) object.
    See [`__anext__()`](../reference/datamodel.html#object.__anext__ "object.__anext__") for details.

    This slot may be set to `NULL` if an object does not implement
    asynchronous iteration protocol.

[unaryfunc](#c.unaryfunc "unaryfunc") [PyAsyncMethods](#c.PyAsyncMethods "PyAsyncMethods").am\_anext[Â¶](#c.PyAsyncMethods.am_anext "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_am_anext` is part of the [Stable ABI](stable.html#stable) since version 3.5.*

    The signature of this function is:

    ```
    PyObject *am_anext(PyObject *self);
    ```

    Must return an [awaitable](../glossary.html#term-awaitable) object.
    See [`__anext__()`](../reference/datamodel.html#object.__anext__ "object.__anext__") for details.
    This slot may be set to `NULL`.

[sendfunc](#c.sendfunc "sendfunc") [PyAsyncMethods](#c.PyAsyncMethods "PyAsyncMethods").am\_send[Â¶](#c.PyAsyncMethods.am_send "Link to this definition")
:   *The corresponding [slot ID](type.html#c.PyType_Slot "PyType_Slot") `Py_am_send` is part of the [Stable ABI](stable.html#stable) since version 3.10.*

    The signature of this function is:

    ```
    PySendResult am_send(PyObject *self, PyObject *arg, PyObject **result);
    ```

    See [`PyIter_Send()`](iter.html#c.PyIter_Send "PyIter_Send") for details.
    This slot may be set to `NULL`.

    Added in version 3.10.

## Slot Type typedefs[Â¶](#slot-type-typedefs "Link to this heading")

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*allocfunc)([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*cls, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") nitems)[Â¶](#c.allocfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The purpose of this function is to separate memory allocation from memory
    initialization. It should return a pointer to a block of memory of adequate
    length for the instance, suitably aligned, and initialized to zeros, but with
    [`ob_refcnt`](structures.html#c.PyObject.ob_refcnt "PyObject.ob_refcnt") set to `1` and [`ob_type`](structures.html#c.PyObject.ob_type "PyObject.ob_type") set to the type argument. If
    the typeâs [`tp_itemsize`](#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize") is non-zero, the objectâs [`ob_size`](structures.html#c.PyVarObject.ob_size "PyVarObject.ob_size") field
    should be initialized to *nitems* and the length of the allocated memory block
    should be `tp_basicsize + nitems*tp_itemsize`, rounded up to a multiple of
    `sizeof(void*)`; otherwise, *nitems* is not used and the length of the block
    should be [`tp_basicsize`](#c.PyTypeObject.tp_basicsize "PyTypeObject.tp_basicsize").

    This function should not do any other instance initialization, not even to
    allocate additional memory; that should be done by [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new").

typedef void (\*destructor)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.destructor "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef void (\*freefunc)(void\*)[Â¶](#c.freefunc "Link to this definition")
:   See [`tp_free`](#c.PyTypeObject.tp_free "PyTypeObject.tp_free").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*newfunc)([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.newfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_new`](#c.PyTypeObject.tp_new "PyTypeObject.tp_new").

typedef int (\*initproc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.initproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_init`](#c.PyTypeObject.tp_init "PyTypeObject.tp_init").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*reprfunc)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.reprfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_repr`](#c.PyTypeObject.tp_repr "PyTypeObject.tp_repr").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*getattrfunc)([PyObject](structures.html#c.PyObject "PyObject") \*self, char \*attr)[Â¶](#c.getattrfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the value of the named attribute for the object.

typedef int (\*setattrfunc)([PyObject](structures.html#c.PyObject "PyObject") \*self, char \*attr, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.setattrfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Set the value of the named attribute for the object.
    The value argument is set to `NULL` to delete the attribute.

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*getattrofunc)([PyObject](structures.html#c.PyObject "PyObject") \*self, [PyObject](structures.html#c.PyObject "PyObject") \*attr)[Â¶](#c.getattrofunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the value of the named attribute for the object.

    See [`tp_getattro`](#c.PyTypeObject.tp_getattro "PyTypeObject.tp_getattro").

typedef int (\*setattrofunc)([PyObject](structures.html#c.PyObject "PyObject") \*self, [PyObject](structures.html#c.PyObject "PyObject") \*attr, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.setattrofunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Set the value of the named attribute for the object.
    The value argument is set to `NULL` to delete the attribute.

    See [`tp_setattro`](#c.PyTypeObject.tp_setattro "PyTypeObject.tp_setattro").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*descrgetfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.descrgetfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_descr_get`](#c.PyTypeObject.tp_descr_get "PyTypeObject.tp_descr_get").

typedef int (\*descrsetfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.descrsetfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_descr_set`](#c.PyTypeObject.tp_descr_set "PyTypeObject.tp_descr_set").

typedef [Py\_hash\_t](hash.html#c.Py_hash_t "Py_hash_t") (\*hashfunc)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.hashfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_hash`](#c.PyTypeObject.tp_hash "PyTypeObject.tp_hash").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*richcmpfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, int)[Â¶](#c.richcmpfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_richcompare`](#c.PyTypeObject.tp_richcompare "PyTypeObject.tp_richcompare").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*getiterfunc)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.getiterfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_iter`](#c.PyTypeObject.tp_iter "PyTypeObject.tp_iter").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*iternextfunc)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.iternextfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    See [`tp_iternext`](#c.PyTypeObject.tp_iternext "PyTypeObject.tp_iternext").

typedef [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") (\*lenfunc)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.lenfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef int (\*getbufferproc)([PyObject](structures.html#c.PyObject "PyObject")\*, [Py\_buffer](buffer.html#c.Py_buffer "Py_buffer")\*, int)[Â¶](#c.getbufferproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

typedef void (\*releasebufferproc)([PyObject](structures.html#c.PyObject "PyObject")\*, [Py\_buffer](buffer.html#c.Py_buffer "Py_buffer")\*)[Â¶](#c.releasebufferproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*unaryfunc)([PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.unaryfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*binaryfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.binaryfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef [PySendResult](iter.html#c.PySendResult "PySendResult") (\*sendfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*\*)[Â¶](#c.sendfunc "Link to this definition")
:   See [`am_send`](#c.PyAsyncMethods.am_send "PyAsyncMethods.am_send").

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*ternaryfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.ternaryfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*ssizeargfunc)([PyObject](structures.html#c.PyObject "PyObject")\*, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t"))[Â¶](#c.ssizeargfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef int (\*ssizeobjargproc)([PyObject](structures.html#c.PyObject "PyObject")\*, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t"), [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.ssizeobjargproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef int (\*objobjproc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.objobjproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

typedef int (\*objobjargproc)([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.objobjargproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

## Examples[Â¶](#examples "Link to this heading")

The following are simple examples of Python type definitions. They
include common usage you may encounter. Some demonstrate tricky corner
cases. For more examples, practical info, and a tutorial, see
[Defining Extension Types: Tutorial](../extending/newtypes_tutorial.html#defining-new-types) and [Defining Extension Types: Assorted Topics](../extending/newtypes.html#new-types-topics).

A basic [static type](#static-types):

```
typedef struct {
    PyObject_HEAD
    const char *data;
} MyObject;

static PyTypeObject MyObject_Type = {
    PyVarObject_HEAD_INIT(NULL, 0)
    .tp_name = "mymod.MyObject",
    .tp_basicsize = sizeof(MyObject),
    .tp_doc = PyDoc_STR("My objects"),
    .tp_new = myobj_new,
    .tp_dealloc = (destructor)myobj_dealloc,
    .tp_repr = (reprfunc)myobj_repr,
};
```

You may also find older code (especially in the CPython code base)
with a more verbose initializer:

```
static PyTypeObject MyObject_Type = {
    PyVarObject_HEAD_INIT(NULL, 0)
    "mymod.MyObject",               /* tp_name */
    sizeof(MyObject),               /* tp_basicsize */
    0,                              /* tp_itemsize */
    (destructor)myobj_dealloc,      /* tp_dealloc */
    0,                              /* tp_vectorcall_offset */
    0,                              /* tp_getattr */
    0,                              /* tp_setattr */
    0,                              /* tp_as_async */
    (reprfunc)myobj_repr,           /* tp_repr */
    0,                              /* tp_as_number */
    0,                              /* tp_as_sequence */
    0,                              /* tp_as_mapping */
    0,                              /* tp_hash */
    0,                              /* tp_call */
    0,                              /* tp_str */
    0,                              /* tp_getattro */
    0,                              /* tp_setattro */
    0,                              /* tp_as_buffer */
    0,                              /* tp_flags */
    PyDoc_STR("My objects"),        /* tp_doc */
    0,                              /* tp_traverse */
    0,                              /* tp_clear */
    0,                              /* tp_richcompare */
    0,                              /* tp_weaklistoffset */
    0,                              /* tp_iter */
    0,                              /* tp_iternext */
    0,                              /* tp_methods */
    0,                              /* tp_members */
    0,                              /* tp_getset */
    0,                              /* tp_base */
    0,                              /* tp_dict */
    0,                              /* tp_descr_get */
    0,                              /* tp_descr_set */
    0,                              /* tp_dictoffset */
    0,                              /* tp_init */
    0,                              /* tp_alloc */
    myobj_new,                      /* tp_new */
};
```

A type that supports weakrefs, instance dicts, and hashing:

```
typedef struct {
    PyObject_HEAD
    const char *data;
} MyObject;

static PyTypeObject MyObject_Type = {
    PyVarObject_HEAD_INIT(NULL, 0)
    .tp_name = "mymod.MyObject",
    .tp_basicsize = sizeof(MyObject),
    .tp_doc = PyDoc_STR("My objects"),
    .tp_flags = Py_TPFLAGS_DEFAULT | Py_TPFLAGS_BASETYPE |
         Py_TPFLAGS_HAVE_GC | Py_TPFLAGS_MANAGED_DICT |
         Py_TPFLAGS_MANAGED_WEAKREF,
    .tp_new = myobj_new,
    .tp_traverse = (traverseproc)myobj_traverse,
    .tp_clear = (inquiry)myobj_clear,
    .tp_alloc = PyType_GenericNew,
    .tp_dealloc = (destructor)myobj_dealloc,
    .tp_repr = (reprfunc)myobj_repr,
    .tp_hash = (hashfunc)myobj_hash,
    .tp_richcompare = PyBaseObject_Type.tp_richcompare,
};
```

A str subclass that cannot be subclassed and cannot be called
to create instances (e.g. uses a separate factory func) using
[`Py_TPFLAGS_DISALLOW_INSTANTIATION`](#c.Py_TPFLAGS_DISALLOW_INSTANTIATION "Py_TPFLAGS_DISALLOW_INSTANTIATION") flag:

```
typedef struct {
    PyUnicodeObject raw;
    char *extra;
} MyStr;

static PyTypeObject MyStr_Type = {
    PyVarObject_HEAD_INIT(NULL, 0)
    .tp_name = "mymod.MyStr",
    .tp_basicsize = sizeof(MyStr),
    .tp_base = NULL,  // set to &PyUnicode_Type in module init
    .tp_doc = PyDoc_STR("my custom str"),
    .tp_flags = Py_TPFLAGS_DEFAULT | Py_TPFLAGS_DISALLOW_INSTANTIATION,
    .tp_repr = (reprfunc)myobj_repr,
};
```

The simplest [static type](#static-types) with fixed-length instances:

```
typedef struct {
    PyObject_HEAD
} MyObject;

static PyTypeObject MyObject_Type = {
    PyVarObject_HEAD_INIT(NULL, 0)
    .tp_name = "mymod.MyObject",
};
```

The simplest [static type](#static-types) with variable-length instances:

```
typedef struct {
    PyObject_VAR_HEAD
    const char *data[1];
} MyObject;

static PyTypeObject MyObject_Type = {
    PyVarObject_HEAD_INIT(NULL, 0)
    .tp_name = "mymod.MyObject",
    .tp_basicsize = sizeof(MyObject) - sizeof(char *),
    .tp_itemsize = sizeof(char *),
};
```