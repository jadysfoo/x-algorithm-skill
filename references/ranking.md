# Ranking

Scope throughout: reviewed public snapshot. Live deployment is unconfirmed.

### XA-008 · Action prediction

A / verified. Phoenix requests candidate-specific predictions. A value model combines predicted actions with configurable weights.

Editorial use — Distinguish content affordances from prediction. Outside the evidence — Individual probabilities and final score.

Sources — [predict](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/home-mixer/scorers/phoenix_scorer.rs#L123) · [weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L76) · [fusion](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L179)

### XA-009 · Weights on predicted actions

A / verified. VM Ranker defaults include favorite 0.708, reply 5, quote 7 and copy-link 20. These multiply predicted action terms in the applicable fusion path.

Editorial use — Correct claims about an observed like or copy multiplying reach. Outside the evidence — Model checkpoint, live weights and user-specific overrides.

Sources — [defaults](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L5) · [copy](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L41) · [quote](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L47) · [weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L76) · [fusion](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L179)

### XA-010 · Negative feedback

A / verified. The model consumes predictions for negative responses, including disinterest, blocking, muting and reporting.

Editorial use — Flag misleading framing or coercion as editorial concerns. Outside the evidence — A reader's negative-feedback probability.

Sources — [negative](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L263) · [weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L76)

### XA-011 · Media-specific terms

A / verified. Photo expansion and video-related predictions have separate terms. Video quality-view terms use eligibility gates.

Editorial use — Recommend a format for the material and note what was inspected. Outside the evidence — Media quality score or universal format boost.

Sources — [media](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L158) · [weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L76)

### XA-012 · Bookmark history

A / verified. Bookmark events are represented in history feature construction. This is evidence about a model input.

Editorial use — Assess whether a reader would want to revisit the post. Outside the evidence — A fixed bookmark payout.

Sources — [bookmark](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/phoenix/xrex/data/recsys/history_id_lists.py#L25)

### XA-013 · Repeated authors in a pool

A / verified. The enabled diversity path counts earlier candidates from an author in score order. Decay 0.5 and floor 0.25 give a second-item multiplier of 0.625.

Editorial use — Distinguish candidate position from a daily publishing cap. Outside the evidence — Another post's position in a real request.

Sources — [div](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L393) · [order](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L397) · [divconfig](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L266) · [weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L76)

### XA-014 · Network-sensitive adjustment

A / verified. Out-of-network weighting can apply to unfollowed authors and, behind a flag, in-network replies or reposts. The ordinary OON scalar default is 0.75. Query class and scoring mode matter.

Editorial use — Clarify which reader and which kind of post are meant. Outside the evidence — Universal stranger penalty or conversation reply multiplier.

Sources — [oon](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/scoring.rs#L416) · [oonparam](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L302) · [weights](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L76) · [ooncontext](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/scoring/value_model.rs#L176)

### XA-015 · Mutual-follow reply term

A / verified. For an eligible mutual author's non-reply, non-repost, an additive default of 15 can change the predicted reply term from 5 to 20.

Editorial use — Explain why an existing reply count has a different meaning. Outside the evidence — Mutuals for a viewer and treatment assignment.

Sources — [mutual](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/weights.rs#L142) · [eligible](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/xai-value-model/inputs.rs#L22) · [boost](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L236) · [defaults](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/vm-ranker/params.rs#L5)

### XA-016 · Historical rollout

B / verified. The upstream note dates a July 10 2026 experiment, broader July 13 use of boost 20, and July 24 change to boost 15. Those values are boosts on the reply term.

Editorial use — Date claims about the historical rollout. Outside the evidence — Today's cohort or deployment.

Sources — [history](https://github.com/xai-org/x-algorithm/blob/303c941ad2758d42e51c1224782d25782e9dcdb6/docs/BIDIRECTIONAL_BOOST_CHANGE.md#L7)
