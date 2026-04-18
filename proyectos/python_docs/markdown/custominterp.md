# Custom Python Interpreters[Â¶](#custom-python-interpreters "Link to this heading")

The modules described in this chapter allow writing interfaces similar to
Pythonâs interactive interpreter. If you want a Python interpreter that
supports some special feature in addition to the Python language, you should
look at the [`code`](code.html#module-code "code: Facilities to implement read-eval-print loops.") module. (The [`codeop`](codeop.html#module-codeop "codeop: Compile (possibly incomplete) Python code.") module is lower-level, used
to support compiling a possibly incomplete chunk of Python code.)

The full list of modules described in this chapter is:

* [`code` â Interpreter base classes](code.html)
  + [Interactive Interpreter Objects](code.html#interactive-interpreter-objects)
  + [Interactive Console Objects](code.html#interactive-console-objects)
* [`codeop` â Compile Python code](codeop.html)