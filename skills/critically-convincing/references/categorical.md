# Categorical arguments

Use three consistently defined classes. The conclusion relates subject S to predicate P. The middle term M occurs in both premises. Put the premise containing P first and the premise containing S second, then the conclusion. Preserve the subject and predicate within each statement.

| Letter | Statement about X and Y | Set test |
| --- | --- | --- |
| A | All X are Y | X is a subset of Y |
| E | No X are Y | X and Y are disjoint |
| I | Some X are Y | Their intersection has a member |
| O | Some X are not Y | X has a member outside Y |

| Figure | First premise | Second premise | All valid moods with empty classes allowed |
| --- | --- | --- | --- |
| 1 | M–P | S–M | AAA, EAE, AII, EIO |
| 2 | P–M | S–M | EAE, AEE, EIO, AOO |
| 3 | M–P | M–S | IAI, AII, OAO, EIO |
| 4 | P–M | M–S | AEE, IAI, EIO |

Every other mood in its figure is invalid under these assumptions. All 256 combinations arise from four choices for each statement and four figures. Each individual occupies one of eight membership regions. Each nonempty selection of occupied regions yields a model. One representative per occupied region suffices because these sentences only test emptiness. This gives 255 models to examine.

Example: all engineers are readers. All editors are readers. Therefore all editors are engineers. Here P means engineer, S means editor, M means reader. This is AAA in figure 2. A single editor who reads and is no engineer suffices when the engineer class may be empty. Add a different engineer who reads if all classes must have members. The error survives.

Use `--exists S`, `--exists M P` or `--exists S M P` only when those existence premises are warranted. A universal alone permits an empty subject. Specify a different method for “most”, probabilities, time, individual identities or relations such as “manages”.
