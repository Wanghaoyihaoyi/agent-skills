---
name: mobile-native
description: Diagnose and fix browser-specific touch, viewport, scroll, keyboard, safe-area and PWA behavior on phones, including uni-app H5 and WeChat WebView. Use for a concrete mobile web problem or an explicitly requested platform pass. Not for native Flutter/Android UI or general motion design.
---

<!-- Source: emilkowalski/skills (skills/mobile-native), lightly edited to drop references to sibling skills not installed here. -->

# Feeling Native On Mobile

## Start with the actual browser

Name the page, device/browser and failing gesture or state. Use the supplied evidence and ask only for a missing target. Reproduce the reported behavior before changing broad defaults. For an explicitly requested mobile pass, prioritize the user's high-frequency flows before polishing edge cases.

Locate the matching section in [browser remedies](references/browser-fixes.md):

| Observed symptom | What to inspect |
| --- | --- |
| Stuck hover, gray tap flash, tap lag, selected button text | Capability-gated hover, visible feedback, touch and selection rules on the affected control |
| Wrong height, keyboard overlap, input zoom, unsafe area, status color | Viewport units, input styling, safe-area and theme settings in the target browser |
| Pull to refresh or gestures conflict | Scroll ownership, relevant axis and the affected gesture surface |
| Fine in desktop emulation but wrong on the phone | Actual device/browser and its viewport/keyboard/gesture behavior |

Prefer a scoped CSS or browser setting over device sniffing or extra JavaScript. Preserve zoom, keyboard focus, text selection where useful, and touch/mouse coexistence. If removing native tap highlight, retain visible interaction feedback. Do not copy the entire baseline into every page.

Verify the original interaction and a neighboring normal interaction; for platform-specific behavior, use target hardware when available. State whether the evidence was a real-device run, emulation, or code inspection, and what remains unchecked. Do not block all useful work when hardware is missing.
