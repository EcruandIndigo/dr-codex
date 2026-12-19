---
name: dr-codex-system-diagram
description: "Create or verify a technical system diagram at an explicitly requested scope."
---

# System Diagram

Default to a read-only source review; author only the diagram the user requests, in the permitted output. Do not publish, start a service or install a renderer.

1. Pin the observed revision or state and label proposals as proposals. Select context, components, sequence, flow, or lifecycle based on the reader's question, not a mandated diagram type.
2. Record only evidenced nodes and edges. Identify protocol, data, direction or state transitions where they change the meaning. Use comparable scope and notation for a before/after. Mark gaps; invented integration edges are not placeholders.
3. Prefer plain linked text or Mermaid source if it is all the surface supports. Use an available compatible local renderer if explicitly needed. Check actual syntax, rendered readability and the meaning of the diagram against the evidence. Do not claim a render from source alone.
4. For a synthetic check, use four nodes and one failure edge. Compare source and rendered arrow endpoints; an attractive diagram with a reversed edge fails. If the requested viewer is inaccessible, hand back a clearly labeled source artifact, not a claimed visible result.

Return the exact output, revision, key source anchors and what was visually checked. Public methods: [C4 views](https://c4model.com/diagrams.html) and [Mermaid renderer usage](https://mermaid.js.org/config/usage.html).
