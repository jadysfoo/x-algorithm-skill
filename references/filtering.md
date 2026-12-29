# Filtering

Scope throughout: reviewed public snapshot. Live deployment is unconfirmed.

### XA-006 · Age window

A / verified. This path compares time decoded from post ID with an inclusive 48-hour maximum.

Editorial use — Check supplied post date for a time-sensitive claim. Outside the evidence — Exposure lifespan across every surface.

Sources — [age](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/age_filter.rs#L28) · [agecap](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/config.rs#L42) · [agewire](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/candidate_pipeline/phoenix_candidate_pipeline.rs#L491)

### XA-007 · Reply and repost filtering

A / verified. Out-of-network reposts and certain replies are removed. Eligible Phoenix home-retrieval replies can pass with flags and ancestry. A reply lacking ancestors fails this filter.

Editorial use — Identify reply and missing parent context. Outside the evidence — Thread reply order and viewer eligibility.

Sources — [reply](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/oon_retweet_reply_filter.rs#L22)

### XA-018 · Source post and quote dedup

A / verified. When enabled, ranked candidates are visited by descending finite score. A collision with retained original, quoted or media-source post IDs can clear the lower candidate's score.

Editorial use — Ask what analysis a quote adds. Outside the evidence — Other candidates and which copy survives.

Sources — [dedup](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/content_dedup.rs#L68) · [dedupgate](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/content_dedup.rs#L18)

### XA-019 · Media identity dedup

A / verified. Media IDs and optional exact content hashes can trigger a collision within the same ranked request.

Editorial use — Identify reused assets when the author provides provenance. Outside the evidence — Global bans or visual similarity inferred from prose.

Sources — [mediaid](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/content_dedup.rs#L73) · [dedupgate](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/content_dedup.rs#L18)

### XA-020 · Seen history

A / verified. The filter evaluates related post IDs against viewer history and Bloom-filter membership with cross-account exemptions.

Editorial use — Recommend substantively new work for a new idea or update. Outside the evidence — Whether any reader saw a post or will be served a revision.

Sources — [seen](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/previously_seen_posts_filter.rs#L42)

### XA-021 · Conversation grouping

A / verified. The conversation filter retains the higher-scoring representative of a group, keeping the prior one on a tie.

Editorial use — Explain why thread members can compete in this feed path. Outside the evidence — Order in a conversation opened directly.

Sources — [convo](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/dedup_conversation_filter.rs#L24)

### XA-022 · Social graph exclusions

A / verified. The filter consults viewer blocks, mutes and relationship fields including quoted authors.

Editorial use — Explain why a text-only edit cannot determine distribution. Outside the evidence — Viewer-specific settings.

Sources — [graph](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/author_socialgraph_filter.rs#L26)
