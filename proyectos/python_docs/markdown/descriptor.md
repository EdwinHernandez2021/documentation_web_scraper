# Descriptor Objects[Â¶](#descriptor-objects "Link to this heading")

âDescriptorsâ are objects that describe some attribute of an object. They are
found in the dictionary of type objects.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyProperty\_Type[Â¶](#c.PyProperty_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for the built-in descriptor types.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDescr\_NewGetSet([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, struct [PyGetSetDef](structures.html#c.PyGetSetDef "PyGetSetDef") \*getset)[Â¶](#c.PyDescr_NewGetSet "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

[PyObject](structures.html#c.PyObject "PyObject") \*PyDescr\_NewMember([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, struct [PyMemberDef](structures.html#c.PyMemberDef "PyMemberDef") \*meth)[Â¶](#c.PyDescr_NewMember "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyMemberDescr\_Type[Â¶](#c.PyMemberDescr_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for member descriptor objects created from
    [`PyMemberDef`](structures.html#c.PyMemberDef "PyMemberDef") structures. These descriptors expose fields of a
    C struct as attributes on a type, and correspond
    to [`types.MemberDescriptorType`](../library/types.html#types.MemberDescriptorType "types.MemberDescriptorType") objects in Python.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyGetSetDescr\_Type[Â¶](#c.PyGetSetDescr_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for get/set descriptor objects created from
    [`PyGetSetDef`](structures.html#c.PyGetSetDef "PyGetSetDef") structures. These descriptors implement attributes
    whose value is computed by C getter and setter functions, and are used
    for many built-in type attributes.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDescr\_NewMethod([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, struct [PyMethodDef](structures.html#c.PyMethodDef "PyMethodDef") \*meth)[Â¶](#c.PyDescr_NewMethod "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyMethodDescr\_Type[Â¶](#c.PyMethodDescr_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for method descriptor objects created from
    [`PyMethodDef`](structures.html#c.PyMethodDef "PyMethodDef") structures. These descriptors expose C functions as
    methods on a type, and correspond to [`types.MemberDescriptorType`](../library/types.html#types.MemberDescriptorType "types.MemberDescriptorType")
    objects in Python.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDescr\_NewWrapper([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, struct wrapperbase \*wrapper, void \*wrapped)[Â¶](#c.PyDescr_NewWrapper "Link to this definition")
:   *Return value: New reference.*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyWrapperDescr\_Type[Â¶](#c.PyWrapperDescr_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for wrapper descriptor objects created by
    [`PyDescr_NewWrapper()`](#c.PyDescr_NewWrapper "PyDescr_NewWrapper") and [`PyWrapper_New()`](#c.PyWrapper_New "PyWrapper_New"). Wrapper
    descriptors are used internally to expose special methods implemented
    via wrapper structures, and appear in Python as
    [`types.WrapperDescriptorType`](../library/types.html#types.WrapperDescriptorType "types.WrapperDescriptorType") objects.

[PyObject](structures.html#c.PyObject "PyObject") \*PyDescr\_NewClassMethod([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, [PyMethodDef](structures.html#c.PyMethodDef "PyMethodDef") \*method)[Â¶](#c.PyDescr_NewClassMethod "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

int PyDescr\_IsData([PyObject](structures.html#c.PyObject "PyObject") \*descr)[Â¶](#c.PyDescr_IsData "Link to this definition")
:   Return non-zero if the descriptor object *descr* describes a data attribute, or
    `0` if it describes a method. *descr* must be a descriptor object; there is
    no error checking.

[PyObject](structures.html#c.PyObject "PyObject") \*PyWrapper\_New([PyObject](structures.html#c.PyObject "PyObject")\*, [PyObject](structures.html#c.PyObject "PyObject")\*)[Â¶](#c.PyWrapper_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

## Built-in descriptors[Â¶](#built-in-descriptors "Link to this heading")

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PySuper\_Type[Â¶](#c.PySuper_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for super objects. This is the same object as
    [`super`](../library/functions.html#super "super") in the Python layer.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyClassMethod\_Type[Â¶](#c.PyClassMethod_Type "Link to this definition")
:   The type of class method objects. This is the same object as
    [`classmethod`](../library/functions.html#classmethod "classmethod") in the Python layer.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyClassMethodDescr\_Type[Â¶](#c.PyClassMethodDescr_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for C-level class method descriptor objects.
    This is the type of the descriptors created for [`classmethod()`](../library/functions.html#classmethod "classmethod") defined in
    C extension types, and is the same object as [`classmethod`](../library/functions.html#classmethod "classmethod")
    in Python.

[PyObject](structures.html#c.PyObject "PyObject") \*PyClassMethod\_New([PyObject](structures.html#c.PyObject "PyObject") \*callable)[Â¶](#c.PyClassMethod_New "Link to this definition")
:   Create a new [`classmethod`](../library/functions.html#classmethod "classmethod") object wrapping *callable*.
    *callable* must be a callable object and must not be `NULL`.

    On success, this function returns a [strong reference](../glossary.html#term-strong-reference) to a new class
    method descriptor. On failure, this function returns `NULL` with an
    exception set.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyStaticMethod\_Type[Â¶](#c.PyStaticMethod_Type "Link to this definition")
:   The type of static method objects. This is the same object as
    [`staticmethod`](../library/functions.html#staticmethod "staticmethod") in the Python layer.

[PyObject](structures.html#c.PyObject "PyObject") \*PyStaticMethod\_New([PyObject](structures.html#c.PyObject "PyObject") \*callable)[Â¶](#c.PyStaticMethod_New "Link to this definition")
:   Create a new [`staticmethod`](../library/functions.html#staticmethod "staticmethod") object wrapping *callable*.
    *callable* must be a callable object and must not be `NULL`.

    On success, this function returns a [strong reference](../glossary.html#term-strong-reference) to a new static
    method descriptor. On failure, this function returns `NULL` with an
    exception set.