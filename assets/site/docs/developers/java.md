# Developing with Java

A Java application uses the k.LAB Engine to work on behalf of an authenticated user. The user scope carries identity and access to services. A session groups related work, and a context scope places an observation request in a digital twin.

The public Java contracts live in the `klab.core.api` module of `klab-services`. Start with the Engine and the user, session and context scope interfaces when tracing the lifetime of a request. The [observation guide](../guide/observations.md) explains the result these contracts represent.

Use [Connect from Java](../digital-twins/topologies.md#connect-from-java) to combine two open twins and refresh the view on a selected Runtime.
