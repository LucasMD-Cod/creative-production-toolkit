# Licensing, attribution, and security policy

## This repository is an integration guide

The listed upstream projects remain separate works. Their source code, skills, examples, media, models, and assets are not automatically relicensed by appearing in this catalog. Follow each upstream project's current license and notices.

Before copying, modifying, redistributing, or commercially using any upstream material:
1. Inspect the upstream `LICENSE`, `NOTICE`, and asset-level terms.
2. Record the exact upstream URL and commit/tag used.
3. Preserve required copyright and attribution notices.
4. Check model, font, music, image, and sample-media terms separately.
5. Recheck terms when upgrading.

## Special attention

- FFmpeg is primarily LGPL with optional GPL components; build configuration matters.
- Remotion has separate licensing terms; confirm whether the intended production use requires a paid license.
- Openverse is a discovery API, not a blanket license. Each asset has its own creator, license, and attribution requirements.
- Third-party music, sound effects, logos, fonts, and screenshots need their own rights review.
- Do not treat an upstream repository's license as permission to use trademarks or third-party media shown in its demos.

## Secrets and private media

- Never commit API tokens, credentials, cookies, private keys, or account exports.
- Do not upload private client footage to external services without authorization.
- Keep raw media, renders, model weights, caches, and generated binaries outside Git unless explicitly required.
- Use GitHub Actions secrets only for a specific documented workflow; never print secrets in logs.

## Responsible reference analysis

Only analyze references that are user-owned, public-domain, or authorized for analysis. Do not circumvent access controls, DRM, authentication, or rate limits. Build an original implementation from observed general motion behavior and use original or properly licensed assets.
