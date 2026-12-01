# The documents

| File | What it holds |
| --- | --- |
| [method/overview.md](method/overview.md) | The method explained for a reader new to it. It binds nothing; where it differs from the requirements or the design, it is corrected. |
| [method/README.md](method/README.md) | The background: what the method is, in a few paragraphs. |
| [method/needs.md](method/needs.md) | The needs of the organisations that would use the method. |
| [method/non-goals.md](method/non-goals.md) | What the method deliberately does not do. |
| [method/requirements.md](method/requirements.md) | The requirements, each naming the need it serves. |
| [method/decisions.md](method/decisions.md) | The design: numbered decisions under seven views, each view with its diagrams. |
| [method/trace.md](method/trace.md) | Which requirement serves which need, and which decision serves which requirement. Generated. |
| [definitions.md](definitions.md) | Every term the documents use, once. |
| [results.md](results.md) | What the studies counted, with their conditions, and what they do not show. |
| [literature.md](literature.md) | What published research says, and where it meets the method. |
| [references.md](references.md) | The sources the method's reasoning draws on, and the neighbouring methods and tools the literature page compares, each with what was read of it and a quote checked against it; and a list of sources not read, with whether each is needed. The literature page cites further sources by author, year and identifier. |

Every document opens with a few lines that say what kind of document it is and what a reader may do with it. The needs, the non-goals and the requirements are approved as version 0.1; the design is a draft. Each document of the method carries a line of links to the others, and every item number is a link to its item; `tools/link_docs.py` writes those links and `tools/trace.py` checks them.
