# 4. Building C and C++ Extensions[Â¶](#building-c-and-c-extensions "Link to this heading")

A C extension for CPython is a shared library (for example, a `.so` file on
Linux, `.pyd` on Windows), which exports an *initialization function*.

See [Defining extension modules](../c-api/extension-modules.html#extension-modules) for details.

## 4.1. Building C and C++ Extensions with setuptools[Â¶](#building-c-and-c-extensions-with-setuptools "Link to this heading")

Building, packaging and distributing extension modules is best done with
third-party tools, and is out of scope of this document.
One suitable tool is Setuptools, whose documentation can be found at
<https://setuptools.pypa.io/en/latest/setuptools.html>.

The [`distutils`](../library/distutils.html#module-distutils "distutils: Removed in 3.12. (deprecated)") module, which was included in the standard library
until Python 3.12, is now maintained as part of Setuptools.