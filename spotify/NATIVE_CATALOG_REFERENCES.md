# Native QR catalog protocol references

NXT implementation: GPL-3.0-only. Uses the already bundled librespot SDK, its published client-library routes and protobuf wire definitions. Collection paging/contains/write and rootlist decoration were cross-checked against devgianlu/go-librespot (GPL-3.0), specifically spclient/library_write.go, spclient/rootlist.go and daemon/library_collections.go on master as inspected 2026-10-24. No application ID, credentials or cookies from those projects are embedded.

- https://github.com/librespot-org/librespot/blob/dev/core/src/spclient.rs
- https://github.com/devgianlu/go-librespot/blob/master/spclient/library_write.go
- https://github.com/devgianlu/go-librespot/blob/master/spclient/rootlist.go
- https://github.com/devgianlu/go-librespot/blob/master/daemon/library_collections.go

Only authenticated account content is requested. Playback permissions, service errors and Retry-After are respected. This is an unofficial client protocol and may change. Search uses context resolution; derived artist/album results and local-library playlist filtering are explicitly labelled. There is no claim of complete global catalog-search equivalence.
