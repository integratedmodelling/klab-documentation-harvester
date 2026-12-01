# Reasoner

The Reasoner interprets declarations against the accepted worldview. It supplies the semantic relationships used in the composer and in model selection.

## Public API

Use `Reasoner.resolveObservable` for the complete observable and `resolveConcept` for a concept. Inspect the active worldview and the meaning returned before requesting an observation.

## Configuration

The service loads `reasoner.yaml`. Worldview sources and authority bindings determine which declarations it can interpret. Inspect the advertised worldview and consistency after a knowledge change.

## Web API

`POST /api/v1/resolve/observable` takes the declaration as text and returns an observable. `GET /public/capabilities` reports the Reasoner’s worldview and revision.
