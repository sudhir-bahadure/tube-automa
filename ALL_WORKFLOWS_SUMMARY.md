# Tube Automa workflow status — December 24, 2026

## MARROW Psychology production path

The primary workflow targets one video per day: five Shorts and two long-form psychology explainers per week. A single workflow routes Wednesday and Sunday runs to long-form and the other days to Shorts. The separate long-form workflow is manual only, preventing a duplicate scheduled Sunday upload. Legacy meme automation is not part of this channel schedule.

The scheduled workflow is guarded by the repository variable `YOUTUBE_AUTOPUBLISH_ENABLED`. This variable is currently unset, so scheduled public uploads are disabled. Manual private tests remain available.

## Provider routing and cost controls

Script generation uses the configured Gemini free route first, then Groq and Cloudflare Workers AI only when each provider has credentials and its free-tier confirmation variable is enabled. Provider limits and availability vary by account, model, and time. A 429 does not guarantee a later fallback will work. The wrapper skips a rate-limited provider for the rest of the same workflow run, tries other explicitly enabled free routes, and stops generation if every route fails. It does not automatically enable paid usage. Provider free tiers may change; this project cannot promise zero cost forever.

## Quality and publishing safeguards

Psychology scripts receive a second-pass review for evidence support, timeline and cause/effect consistency, clarity, accurate titles, and clinical boundaries. Rejected or malformed reviews stop the run. Keep the public gate disabled until a current private sample has passed content and upload inspection.

YouTube recommendations are personalized and cannot be guaranteed by upload cadence. Daily output is a production target, not evidence of future views or monetization.

## Channel and monetization baseline

YouTube Studio showed 37 subscribers, no qualifying public uploads or public watch hours in the prior windows, and 9 qualified Shorts views as of December 18, 2026. Those figures make a three-month monetization goal ambitious and uncertain.

For new YPP applicants, YouTube's published standard is 1,000 subscribers plus 4,000 valid public watch hours in the prior 12 months or 10 million valid public Shorts views in 90 days through January 31, 2027. YouTube states that new applicants from February 1, 2027 need 8,000 valid public watch hours or 20 million valid public Shorts views, alongside 1,000 subscribers. The expanded YPP entry tier has lower thresholds for early features in eligible regions; it is not the full advertising-revenue threshold. Verify current eligibility in YouTube Studio before applying.

Private uploads do not count toward public eligibility thresholds. Treat targets as arithmetic planning scenarios, not forecasts or promises.

## Current verification and next action

The editorial-review tests passed in CI on commit `7fca64e`. A new regression check now verifies that a provider is not called again after a 429 in the same workflow run. The next meaningful check is a private test on the latest workflow that exercises provider fallback and editorial review. Inspect the script, rendered video, thumbnail, processing status, and privacy before any public schedule change.
