# `curses.panel` â A panel stack extension for curses[Â¶](#module-curses.panel "Link to this heading")

---

Panels are windows with the added feature of depth, so they can be stacked on
top of each other, and only the visible portions of each window will be
displayed. Panels can be added, moved up or down in the stack, and removed.

## Functions[Â¶](#functions "Link to this heading")

The module `curses.panel` defines the following functions:

curses.panel.bottom\_panel()[Â¶](#curses.panel.bottom_panel "Link to this definition")
:   Returns the bottom panel in the panel stack.

curses.panel.new\_panel(*win*)[Â¶](#curses.panel.new_panel "Link to this definition")
:   Returns a panel object, associating it with the given window *win*. Be aware
    that you need to keep the returned panel object referenced explicitly. If you
    donât, the panel object is garbage collected and removed from the panel stack.

curses.panel.top\_panel()[Â¶](#curses.panel.top_panel "Link to this definition")
:   Returns the top panel in the panel stack.

curses.panel.update\_panels()[Â¶](#curses.panel.update_panels "Link to this definition")
:   Updates the virtual screen after changes in the panel stack. This does not call
    [`curses.doupdate()`](curses.html#curses.doupdate "curses.doupdate"), so youâll have to do this yourself.

## Panel Objects[Â¶](#panel-objects "Link to this heading")

Panel objects, as returned by [`new_panel()`](#curses.panel.new_panel "curses.panel.new_panel") above, are windows with a
stacking order. Thereâs always a window associated with a panel which determines
the content, while the panel methods are responsible for the windowâs depth in
the panel stack.

Panel objects have the following methods:

Panel.above()[Â¶](#curses.panel.Panel.above "Link to this definition")
:   Returns the panel above the current panel.

Panel.below()[Â¶](#curses.panel.Panel.below "Link to this definition")
:   Returns the panel below the current panel.

Panel.bottom()[Â¶](#curses.panel.Panel.bottom "Link to this definition")
:   Push the panel to the bottom of the stack.

Panel.hidden()[Â¶](#curses.panel.Panel.hidden "Link to this definition")
:   Returns `True` if the panel is hidden (not visible), `False` otherwise.

Panel.hide()[Â¶](#curses.panel.Panel.hide "Link to this definition")
:   Hide the panel. This does not delete the object, it just makes the window on
    screen invisible.

Panel.move(*y*, *x*)[Â¶](#curses.panel.Panel.move "Link to this definition")
:   Move the panel to the screen coordinates `(y, x)`.

Panel.replace(*win*)[Â¶](#curses.panel.Panel.replace "Link to this definition")
:   Change the window associated with the panel to the window *win*.

Panel.set\_userptr(*obj*)[Â¶](#curses.panel.Panel.set_userptr "Link to this definition")
:   Set the panelâs user pointer to *obj*. This is used to associate an arbitrary
    piece of data with the panel, and can be any Python object.

Panel.show()[Â¶](#curses.panel.Panel.show "Link to this definition")
:   Display the panel (which might have been hidden).

Panel.top()[Â¶](#curses.panel.Panel.top "Link to this definition")
:   Push panel to the top of the stack.

Panel.userptr()[Â¶](#curses.panel.Panel.userptr "Link to this definition")
:   Returns the user pointer for the panel. This might be any Python object.

Panel.window()[Â¶](#curses.panel.Panel.window "Link to this definition")
:   Returns the window object associated with the panel.