# Policies[Â¶](#policies "Link to this heading")

Warning

Policies are deprecated and will be removed in Python 3.16.
Users are encouraged to use the [`asyncio.run()`](asyncio-runner.html#asyncio.run "asyncio.run") function
or the [`asyncio.Runner`](asyncio-runner.html#asyncio.Runner "asyncio.Runner") with *loop\_factory* to use
the desired loop implementation.

An event loop policy is a global object
used to get and set the current [event loop](asyncio-eventloop.html#asyncio-event-loop),
as well as create new event loops.
The default policy can be [replaced](#asyncio-policy-get-set) with
[built-in alternatives](#asyncio-policy-builtin)
to use different event loop implementations,
or substituted by a [custom policy](#asyncio-custom-policies)
that can override these behaviors.

The [policy object](#asyncio-policy-objects)
gets and sets a separate event loop per *context*.
This is per-thread by default,
though custom policies could define *context* differently.

Custom event loop policies can control the behavior of
[`get_event_loop()`](asyncio-eventloop.html#asyncio.get_event_loop "asyncio.get_event_loop"), [`set_event_loop()`](asyncio-eventloop.html#asyncio.set_event_loop "asyncio.set_event_loop"), and [`new_event_loop()`](asyncio-eventloop.html#asyncio.new_event_loop "asyncio.new_event_loop").

Policy objects should implement the APIs defined
in the [`AbstractEventLoopPolicy`](#asyncio.AbstractEventLoopPolicy "asyncio.AbstractEventLoopPolicy") abstract base class.

## Getting and Setting the Policy[Â¶](#getting-and-setting-the-policy "Link to this heading")

The following functions can be used to get and set the policy
for the current process:

asyncio.get\_event\_loop\_policy()[Â¶](#asyncio.get_event_loop_policy "Link to this definition")
:   Return the current process-wide policy.

    Deprecated since version 3.14: The `get_event_loop_policy()` function is deprecated and
    will be removed in Python 3.16.

asyncio.set\_event\_loop\_policy(*policy*)[Â¶](#asyncio.set_event_loop_policy "Link to this definition")
:   Set the current process-wide policy to *policy*.

    If *policy* is set to `None`, the default policy is restored.

    Deprecated since version 3.14: The `set_event_loop_policy()` function is deprecated and
    will be removed in Python 3.16.

## Policy Objects[Â¶](#policy-objects "Link to this heading")

The abstract event loop policy base class is defined as follows:

*class* asyncio.AbstractEventLoopPolicy[Â¶](#asyncio.AbstractEventLoopPolicy "Link to this definition")
:   An abstract base class for asyncio policies.

    get\_event\_loop()[Â¶](#asyncio.AbstractEventLoopPolicy.get_event_loop "Link to this definition")
    :   Get the event loop for the current context.

        Return an event loop object implementing the
        [`AbstractEventLoop`](asyncio-eventloop.html#asyncio.AbstractEventLoop "asyncio.AbstractEventLoop") interface.

        This method should never return `None`.

        Changed in version 3.6.

    set\_event\_loop(*loop*)[Â¶](#asyncio.AbstractEventLoopPolicy.set_event_loop "Link to this definition")
    :   Set the event loop for the current context to *loop*.

    new\_event\_loop()[Â¶](#asyncio.AbstractEventLoopPolicy.new_event_loop "Link to this definition")
    :   Create and return a new event loop object.

        This method should never return `None`.

    Deprecated since version 3.14: The `AbstractEventLoopPolicy` class is deprecated and
    will be removed in Python 3.16.

asyncio ships with the following built-in policies:

*class* asyncio.DefaultEventLoopPolicy[Â¶](#asyncio.DefaultEventLoopPolicy "Link to this definition")
:   The default asyncio policy. Uses [`SelectorEventLoop`](asyncio-eventloop.html#asyncio.SelectorEventLoop "asyncio.SelectorEventLoop")
    on Unix and [`ProactorEventLoop`](asyncio-eventloop.html#asyncio.ProactorEventLoop "asyncio.ProactorEventLoop") on Windows.

    There is no need to install the default policy manually. asyncio
    is configured to use the default policy automatically.

    Changed in version 3.8: On Windows, [`ProactorEventLoop`](asyncio-eventloop.html#asyncio.ProactorEventLoop "asyncio.ProactorEventLoop") is now used by default.

    Changed in version 3.14: The [`get_event_loop()`](asyncio-eventloop.html#asyncio.get_event_loop "asyncio.get_event_loop") method of the default asyncio policy now
    raises a [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError") if there is no set event loop.

    Deprecated since version 3.14: The `DefaultEventLoopPolicy` class is deprecated and
    will be removed in Python 3.16.

*class* asyncio.WindowsSelectorEventLoopPolicy[Â¶](#asyncio.WindowsSelectorEventLoopPolicy "Link to this definition")
:   An alternative event loop policy that uses the
    [`SelectorEventLoop`](asyncio-eventloop.html#asyncio.SelectorEventLoop "asyncio.SelectorEventLoop") event loop implementation.

    [Availability](intro.html#availability): Windows.

    Deprecated since version 3.14: The `WindowsSelectorEventLoopPolicy` class is deprecated and
    will be removed in Python 3.16.

*class* asyncio.WindowsProactorEventLoopPolicy[Â¶](#asyncio.WindowsProactorEventLoopPolicy "Link to this definition")
:   An alternative event loop policy that uses the
    [`ProactorEventLoop`](asyncio-eventloop.html#asyncio.ProactorEventLoop "asyncio.ProactorEventLoop") event loop implementation.

    [Availability](intro.html#availability): Windows.

    Deprecated since version 3.14: The `WindowsProactorEventLoopPolicy` class is deprecated and
    will be removed in Python 3.16.

## Custom Policies[Â¶](#custom-policies "Link to this heading")

To implement a new event loop policy, it is recommended to subclass
[`DefaultEventLoopPolicy`](#asyncio.DefaultEventLoopPolicy "asyncio.DefaultEventLoopPolicy") and override the methods for which
custom behavior is wanted, e.g.:

```
class MyEventLoopPolicy(asyncio.DefaultEventLoopPolicy):

    def get_event_loop(self):
        """Get the event loop.

        This may be None or an instance of EventLoop.
        """
        loop = super().get_event_loop()
        # Do something with loop ...
        return loop

asyncio.set_event_loop_policy(MyEventLoopPolicy())
```