# Agent-based modeling

A field observer can remember changes it perceives and answer questions about them. Publish this k.Actors behavior in a project visible to the user who will create the observer.

```kactors
behavior field.watch
    "Remember the last observation change this observer perceived."
    version 1.0

action init:
    def last_change "none"

@handle(CONTEXT_OBSERVATION_COMMITTED)
action remember(event):
    set last_change [event.eventId]

@handle(LAST_CHANGE)
action report:
    return last_change
```

Put `@bind(field.watch)` immediately above the k.IM `define observer` declaration for an individual with agent semantics. Submit the definition in the twin. After the actor starts, commit a change visible to that observer. A peer can find the running actor with `ctx.agents(:handles LAST_CHANGE)`, resolve an item's stable `ref` with `ctx.agent(ref)` and ask the resulting handle for `LAST_CHANGE`. Its answer changes from `"none"` to the committed event ID. A passive observation can host a read-only `task`.

The twin can also have one coordinating actor specified by `behaviorUrn` at creation. Its `self` is the Context peer. An observation actor with the `core.context` import can borrow its Context peer with `context.current()`. Save peer references for later contact and resolve them again after a preserving restart. [Work in a digital twin](index.md)
