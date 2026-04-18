# `tkinter.colorchooser` â Color choosing dialog[Â¶](#module-tkinter.colorchooser "Link to this heading")

**Source code:** [Lib/tkinter/colorchooser.py](https://github.com/python/cpython/tree/3.14/Lib/tkinter/colorchooser.py)

---

The `tkinter.colorchooser` module provides the [`Chooser`](#tkinter.colorchooser.Chooser "tkinter.colorchooser.Chooser") class
as an interface to the native color picker dialog. `Chooser` implements
a modal color choosing dialog window. The `Chooser` class inherits from
the [`Dialog`](dialog.html#tkinter.commondialog.Dialog "tkinter.commondialog.Dialog") class.

*class* tkinter.colorchooser.Chooser(*master=None*, *\*\*options*)[Â¶](#tkinter.colorchooser.Chooser "Link to this definition")

tkinter.colorchooser.askcolor(*color=None*, *\*\*options*)[Â¶](#tkinter.colorchooser.askcolor "Link to this definition")
:   Create a color choosing dialog. A call to this method will show the window,
    wait for the user to make a selection, and return the selected color (or
    `None`) to the caller.

See also

Module [`tkinter.commondialog`](dialog.html#module-tkinter.commondialog "tkinter.commondialog: Tkinter base class for dialogs")
:   Tkinter standard dialog module