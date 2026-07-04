TITLE (top center, bold): "Agent Memory: Layered Compression" — handwritten style bold title, with a small subtitle below: "3-Tier Architecture"

LAYOUT (direction): top → bottom, three horizontal partitions stacked vertically

NODES (each with icon + English label + Chinese sub-label):

- Node 1 (Pink node, soft pastel pink fill): label "User Input", icon: chat bubble, sub-label: "dialogue turns"
- Node 2 (Blue node, soft pastel blue fill): label "Layer 1: Recent (N turns)", icon: clock, sub-label: "keep original text"
- Node 3 (Purple node, soft pastel purple fill): label "Layer 2: Constraints (KV)", icon: lock/key, sub-label: "structured extraction"
- Node 4 (Green node, soft pastel green fill): label "Layer 3: Summary", icon: book, sub-label: "topic compression"
- Node 5 (Blue node, same blue): label "LLM Context", icon: brain, sub-label: "merged output"

CONNECTIONS:
- Solid arrow from Node 1 to Node 2, label: "append"
- Dashed arrow from Node 2 to Node 3, label: "evict & extract"
- Dashed arrow from Node 3 to Node 4, label: "overflow > 50"
- Solid arrow from Node 2 to Node 5, label: "recent N"
- Solid arrow from Node 3 to Node 5, label: "system prompt"
- Dashed arrow from Node 4 to Node 5, label: "history context"

PARTITIONS (dotted boxes):
- Partition 1 (top): "Input Layer" — contains Node 1
- Partition 2 (middle): "Memory Tiers" — contains Nodes 2, 3, 4
- Partition 3 (bottom): "Output" — contains Node 5

DECORATIONS: Small doodle stars near Node 4 (indicating "highest compression"), a tiny clock icon next to the sliding window concept, a small checkmark near Node 3

ANNOTATIONS:
- Next to Node 2: "slides window"
- Next to Node 3: "locks constraints"
- Next to Node 4: "theme only"
- Below partition 2: right-pointing arrow with "info density decreases ↓, compression increases ↓"

BOTTOM: "Keep the details, compress the themes" in stylized handwritten text

STYLE: Hand-drawn whiteboard feel, clean engineering diagram, generous whitespace between nodes, pastel macaron color fills for nodes, rounded rectangles with visible corner radius, no dark backgrounds, thin clean arrows
