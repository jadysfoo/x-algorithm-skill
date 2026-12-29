# Retrieval

Scope throughout: reviewed public snapshot. Live deployment is unconfirmed.

### XA-001 · Mixed retrieval

A / verified. The assembled candidate list includes Thunder, Phoenix, SimClusters and additional sources. Individual requests use gates and caches.

Editorial use — Name the subject for readers with different context. Outside the evidence — Which source supplied a reader's post.

Sources — [pipeline](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs#L434)

### XA-002 · Follow network

A / verified. Thunder constructs an in-network request from the viewer's followed IDs and exclusions.

Editorial use — Identify references that assume a follow relationship. Outside the evidence — Actual viewer graph.

Sources — [thunder](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/sources/thunder_source.rs#L28)

### XA-003 · Discovery retrieval

A / verified. Phoenix retrieval reads the viewer's sequence and gates on request type, cache and network-only mode.

Editorial use — Run the stranger comprehension test. Outside the evidence — Embeddings, neighbors and exposure.

Sources — [phoenix](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/sources/phoenix_source.rs#L107)

### XA-004 · Request size

A / verified. The default prediction request can take 2,800 candidates. Its cap uses the greater of 2,800 and the configured scores result size.

Editorial use — Explain why 2,800 is a default bound for this request. Outside the evidence — Inventory size or upper bound across all configurations.

Sources — [request](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/util/phoenix_request.rs#L309) · [clientcap](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/util/phoenix_request.rs#L30) · [cap](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/param.rs#L1970)

### XA-005 · Post pipeline result size

A / verified. This pipeline returns a result-size setting of 35. Blending and later serving determine what reaches a screen.

Editorial use — Distinguish selected posts from displayed items. Outside the evidence — Actual number viewed.

Sources — [output](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs#L1269) · [page](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/config.rs#L21)

### XA-017 · Small-author exploration

A / verified. A conditional path checks follower count at most 50,000, age at most 7,200 seconds and home views below 200 with the published defaults. It also tests authorship type, corpus, position and optionally language before selection.

Editorial use — Check which supplied metrics match the definitions. Outside the evidence — Selection, exact audience, guaranteed impressions.

Sources — [cold](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/scorers/author_cold_start.rs#L352) · [coldparams](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/param.rs#L780)
