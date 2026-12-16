![zaslon-interface-kit](cover.jpg)

# ZASLON · Interface Motion

Check exported components at 320, 390 and 1440 px in a browser with external requests blocked.

[Русский](README.md) · [ZASLON](https://zelon.org/) · [Skill](skills/zaslon-interface-motion/SKILL.md)

Kalter's agent toolkit for original product-page composition, scoped React animation and accessible interaction behavior. Developed while redesigning ZASLON, with Slidshift and Designbookmark Motion as visual references.

## Version 1.2.0

Use Python Playwright with Chrome to check a local example offline at three widths. Test the actual interaction separately.

    python3 skills/zaslon-interface-motion/scripts/check-demo.py demo.html --channel chrome

## Version 1.1.0

The [component guide](skills/zaslon-interface-motion/references/components.md) covers interactions, prompts and delivery checks. The React hook now targets wrappers marked with `data-motion-enter`. When upgrading, add the attribute or pass a selector such as `.reveal` as the fourth argument. Unmarked headings and cards now remain still by default.

## Install

```bash
npx skills add mrakBH/zaslon-interface-kit --skill zaslon-interface-motion
```

Or copy the skill folder into your agent's skills directory. A SKILL.md-compatible agent is required. The skill does not automatically install runtime dependencies.

For Claude Code:

```text
/plugin marketplace add mrakBH/zaslon-interface-kit
/plugin install zaslon-interface-kit@zaslon-interface
```

## Included

- A focused design-and-motion workflow.
- A scoped React/GSAP entry-animation hook with cleanup and reduced-motion handling.
- An optional UI SDK integration guide for keyboard, focus, selection and popup behavior.

You can also give your agent this repository URL and ask it to read the skill. Sharing a link provides context; it does not install software.

## Applied to ZASLON

| Before | After |
|---|---|
| ![Before](https://zelon.org/assets/interface-kit/home-before.jpg) | ![After](https://zelon.org/assets/interface-kit/home-after.jpg) |

[Case study (Russian)](https://zelon.org/blog/zaslon-motion-redesign-before-after/)

## Provenance and limits

An original ZASLON toolkit, not an official Vercel product or fork. UI SDK is a separate beta behavior library under Apache-2.0; its source is not bundled. The ZASLON marketing implementation uses CSS and GSAP, not the UI SDK runtime. Slidshift assets and copy are not included.

Original instructions and hook: MIT. Runtime dependencies retain their own licenses. No hooks, MCP services, secrets or hidden network calls. No unmeasured conversion or frame-rate guarantees.
