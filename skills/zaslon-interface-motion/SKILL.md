---
name: zaslon-interface-motion
description: "Build and improve product interfaces, reusable components and motion galleries from a task, reference or existing implementation. Covers interaction design, visual direction, export parity and optional React motion."
---

# ZASLON · Interface Motion

## Acceptance check

For a component catalog, test the exported document offline in a sandbox at 320 and 1440 px. Compare two real actions, recovery and parameters with the copy shown in the gallery. Use the script in scripts/check-demo.py for local static demos. Test membership boundaries independently of visual blur.

Start from the user’s actual interaction and current implementation. Preserve working routes, permissions, payment paths, user content and chosen theme. A visual reference can inform motion, composition and usability. Create original code, text and artwork or use material with appropriate rights and required credits.

## Choose a surface

- A gallery is a tool for finding, trying and reusing examples. Put examples and navigation within immediate reach. Keep the surrounding controls consistent while individual demonstrations can have distinct art direction. For a component, gallery, prompt or export, use [component practice](references/components.md).
- For a landing page, establish the offer and a genuine next step near a credible demonstration. For an editor or dashboard, prioritize the working object and reversible controls. For a reader, prioritize legibility and continuity.
- For a localized defect, reproduce it, fix its cause and inspect adjacent states. Keep the rest of the product intact.

## Design decisions

Translate the reference into observable advantages at comparable sizes. Consider where the eye goes, what survives at thumbnail scale, the cost of finding an item, and whether the outcome is evident after interaction. Keep the relevant principle even when the reference's palette, grid or technology does not fit.

For a broad redesign with uncertain direction, explore materially different approaches on the same real example. Choose using legibility, recognizability, ease of use, distinctiveness and implementation cost. Build the strongest direction without a second approval when implementation is already requested. Preserve a before view when useful.

## Implementation

Choose the renderer per effect and target. Native HTML and CSS suit controls, SVG suits scalable geometry, Canvas suits dense drawing, WebGL suits spatial scenes and shaders, and a timeline can help coordinated changes. Consider the existing runtime, export format, device budget and fallback. Keep controls semantic and meaning available if a renderer fails. For complex keyboard or selection behavior consult [UI SDK guidance](references/ui-sdk.md) when relevant.

Use motion to explain a change, preserve context, or intentionally create a visual experience. Both restrained and expressive movement are valid. Test interruption, reversal, touch and keyboard. Pause continuous decorative work offscreen. Respect the site and OS motion preferences. The optional [React example](assets/usePageMotion.js) is for opt-in entrances in GSAP projects. It does not own application state or persistent effects.

## Review

Inspect a real build at the user's viewport and a narrow layout. Exercise the actual control and a second action. Check contrast, focus recovery, overflow, empty states and reduced motion where applicable. Compare the rendered result with the intended behavior. Fix material defects and rerun affected checks. Report observed improvements, unverified limits and any trade-offs. Technical checks cannot establish audience preference or competitive parity.
