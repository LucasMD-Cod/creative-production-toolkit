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


---

# Upstream license audit

Checked against upstream repository license files on 2026-12-10. This is a preliminary repository-level audit, not legal advice and not a substitute for checking asset-level rights or the exact commit used.

| Upstream | Observed license | Status / caveat |
|---|---|---|
| NiazMorshed2007/reanimate | MIT | License file inspected. Preserve notice if redistributing covered material. |
| LottieFiles/motion-design-skill | MIT | License file inspected. |
| Tejashmakwana/motionmaxxing | Apache-2.0 | License file inspected; early-release project. |
| Leonxlnx/cinetic | MIT | License file inspected. Remotion and bundled assets have separate terms. |
| Vincentwei1021/mg-styles-15 | MIT | License file inspected; review individual source/media assets too. |
| alchaincyf/huashu-art-motion | MIT | License file inspected; demo artworks/media can carry their own rights. |
| EL4CTEO/blender-skills | MIT | License file inspected. Blender itself is separately licensed. |
| ManimCommunity/manim | MIT | License file inspected. |
| alexgreensh/anidoodle | Apache-2.0 | License file inspected. |
| m-bain/whisperX | BSD-2-Clause | License file inspected. Model weights and model services may have separate terms. |
| FFmpeg/FFmpeg | LGPL by default; optional GPL components | README confirms mixed licensing. Exact build configuration determines obligations; inspect COPYING files and build flags. |
| remotion-dev/skills | Needs verification | Root LICENSE path was not confirmed in this audit. Inspect upstream license and Remotion product terms. |
| pmndrs/react-postprocessing | Needs verification | Confirm exact upstream license file and transitive dependencies. |
| Alchemist0823/three.quarks | Needs verification | Confirm exact upstream license and Three.js compatibility. |
| librosa/librosa | Needs verification | Confirm upstream license and dependency notices. |
| storytold/effectcraft | Needs verification | Confirm upstream license, current maturity, and bundled assets. |
| cocopon/tweakpane | Needs verification | Confirm upstream license and dependency notices. |
| WordPress/openverse API | API terms / per-asset licenses | API terms govern service use; every returned image/audio asset has its own creator and license metadata. |

## Required release gate

Before shipping or redistributing a project that incorporates an upstream tool:
1. Pin the upstream release or commit.
2. Recheck the license at that exact revision.
3. Preserve required copyright, license, and NOTICE files.
4. Review fonts, music, sound effects, sample images, logos, model weights, and other media separately.
5. Record asset creator, source URL, license URL, attribution text, and retrieval date.
6. For FFmpeg, record the build configuration and whether GPL components are enabled.
7. For Remotion, verify current commercial licensing requirements for the intended team and use case.

Do not infer permission to use a brand or third-party asset merely because it appears in a repository demo.
