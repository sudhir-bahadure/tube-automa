# Free AI fallback setup

Tube Automa routes script requests through this order:

1. The configured Gemini model, restricted to the approved free-model list.
2. Other approved Gemini free models available to the Google project.
3. Groq `openai/gpt-oss-20b`, only when `GROQ_API_KEY` and `GROQ_FREE_TIER_CONFIRMED=true` are present.
4. Cloudflare Workers AI `@cf/zai-org/glm-4.7-flash`, only when the account ID, API token, and `CLOUDFLARE_WORKERS_FREE_CONFIRMED=true` are present.

Topic selection comes from the curated queue in `src/topic_bank.py`, avoiding a separate model request. The queue uses past successful topics to prevent repeats and may use recent channel or competitor titles only as broad category signals. It does not claim that a topic is currently trending. Script generation makes bounded retries for transient failures. A provider returning a rate-limit response is skipped for the rest of that workflow run; other explicitly enabled free routes may be tried once. If every route fails, generation stops and no video is uploaded.

## Quotas and cost safeguards

- Gemini limits depend on the project, model, and account. Use the Google AI Studio rate-limit dashboard as the source of truth. The script and editorial review can require up to two model requests per video, with extra requests possible only for transient retries or alternate approved models.
- Groq limits vary by organization and model. Check the [current rate-limit documentation](https://console.groq.com/docs/rate-limits) and the account limits page. A 429 is not retried against that provider in the same workflow run.
- Cloudflare Workers AI Free currently documents 10,000 Neurons per day. Capacity limits can also produce 429 responses before that allocation is exhausted. Check [pricing and current limits](https://developers.cloudflare.com/workers-ai/platform/pricing/); no paid fallback is enabled.
- These providers are independent fallbacks, not a guarantee against downtime, quotas, account restrictions, or 429 responses. If all configured free routes fail, the workflow holds the video rather than using a paid route or publishing incomplete content.
- Keep the Gemini API project on its free tier with billing disabled. The workflow requires `GEMINI_BILLING_DISABLED_CONFIRMED=true` when a Gemini key is configured.
- Set `GROQ_FREE_TIER_CONFIRMED=true` only after verifying the account is on the free tier. Do not upgrade it or add a payment method for this automation.
- Set `CLOUDFLARE_WORKERS_FREE_CONFIRMED=true` only after verifying the account and model remain on the free plan.
- Store credentials as GitHub Actions secrets and confirmation flags as repository variables. Never put credentials in source files, logs, or chat.
- Free-tier terms, quotas, models, and capacity can change. These safeguards cannot promise zero cost forever or uninterrupted service.

## GitHub repository settings

Optional secrets:

- `GROQ_API_KEY`
- `CLOUDFLARE_ACCOUNT_ID`
- `CLOUDFLARE_API_TOKEN`

Optional variables, each defaulting to disabled:

- `GROQ_FREE_TIER_CONFIRMED`
- `CLOUDFLARE_WORKERS_FREE_CONFIRMED`

Keep `GEMINI_BILLING_DISABLED_CONFIRMED=true` only while the Gemini project's billing remains disabled. Keep `YOUTUBE_AUTOPUBLISH_ENABLED` unset or `false` until a current private test passes content and upload inspection.
