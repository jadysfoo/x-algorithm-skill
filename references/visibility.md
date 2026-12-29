# Visibility

Scope throughout: reviewed public snapshot. Live deployment is unconfirmed.

### XA-023 · Visibility decisions

A / verified. In this stage Drop, Tombstone and NotEvaluated remove a candidate. Other action variants are handled differently. Separate label-dependent rules specify audiences and actions.

Editorial use — Separate a visible content concern from an enforcement diagnosis. Outside the evidence — Actual labels or actions on an account.

Sources — [vf](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/filters/vf_filter.rs#L22) · [label](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/visibility-filtering/rules/tweet_rules.rs#L21)

### XA-024 · Under the Hood report

A / verified. The interface supports a prior-month aggregate label report and pilot or unavailable states.

Editorial use — Direct users to their own report and interpret supplied fields. Outside the evidence — Live eligibility, completeness and cause of one post's reach.

Sources — [uth](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/under-the-hood/jetfuel/routes/index.tsx#L48) · [pilot](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/under-the-hood/jetfuel/routes/_lib/ui.tsx#L13)

### XA-025 · Home versus direct visit

B / partially_verified. An upstream maintainer comment beside Home Mixer weights describes direct navigation as having no ranking impact for the home-served interaction discussed. The comment does not trace all ingestion consumers.

Editorial use — Discourage organized engagement and cite the limited scope. Outside the evidence — Attribution across analytics, search and every model.

Sources — [comment](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/params/param.rs#L499)

### XA-026 · Authentic participation

B / verified. X policy covers coordinated engagement exchanges and repetitive or unsolicited spam. Enforcement is contextual.

Editorial use — Identify explicit exchanges or individual duplicate promotions when evidence exists. Outside the evidence — A numerical rapid-reply threshold or account ruling.

Sources — [auth](https://help.x.com/en/rules-and-policies/authenticity)

### XA-027 · Unsafe destinations

B / verified. X describes warnings and blocking for certain harmful or deceptive links.

Editorial use — Point out visible mismatches and ask for destination evidence. Outside the evidence — Live reputation from text alone.

Sources — [links](https://help.x.com/en/safety-and-security/phishing-spam-and-malware-links)
