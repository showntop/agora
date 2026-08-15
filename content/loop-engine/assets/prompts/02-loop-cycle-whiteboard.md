---
type: flowchart
style: tech-whiteboard
aspect: "1:1"
---

A rich, detailed hand-drawn whiteboard style technical diagram on pure white background. No Chinese characters. No hex codes as labels.

TITLE (top center, bold hand-lettered): "Agent Loop"

LAYOUT: Three rounded-rectangle nodes arranged in a circular flow (clockwise), connected by labeled curved arrows forming a closed loop. A dashed partition box surrounds all three nodes with a label "One Cycle" at top-left corner.

NODES:
- Top node (soft pastel blue fill): label "Execute", sub-label "call tool / run code", icon: a small gear icon
- Right node (soft pastel green fill): label "Check", sub-label "is result good?", icon: a small magnifying glass
- Bottom node (soft pastel pink fill): label "Adjust", sub-label "change approach", icon: a small wrench

CONNECTIONS:
- Execute → Check: solid curved arrow, label "output"
- Check → Adjust: solid curved arrow, label "not good"
- Adjust → Execute: solid curved arrow, label "retry"
- Check → (exit): dashed arrow going out to the right, label "done!" with a small checkmark

PARTITIONS: Dashed border box around all three nodes, label "One Cycle" at top-left.

DECORATIONS: Small star icon near the "done!" exit arrow. A small stick figure character in the bottom-right corner watching the loop, with a speech bubble saying "hands off!". Small doodle underline beneath the title.

ANNOTATIONS: Next to "Execute" node, a small note: "Agent acts". Next to "Check" node: "Agent evaluates". Next to "Adjust" node: "Agent learns".

BOTTOM (hand-lettered): "= the loop that runs your Agent"

STYLE: Hand-drawn whiteboard aesthetic. Rounded rectangle nodes with thin hand-drawn borders. Stick figure with speech bubble. Doodle decorations. Generous but purposeful white space. Every English word spelled exactly. No watermarks.
