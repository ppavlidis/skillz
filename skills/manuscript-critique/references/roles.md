# Reviewer roles

Describe each by expertise and task. Fill in the field. Do not model a role on a named person.

| role | reads | task |
|---|---|---|
| **Most affected expert** | all | Senior investigator whose approach or findings the paper challenges or builds past. Find where the paper claims more than it shows, misdescribes current practice in the field, or omits methods developed for the very problem it raises. |
| **Statistician** | all | Independent, no stake. Does each headline sentence follow? Could the design produce it? Nulls, independence, power, multiplicity, forking paths. |
| **Null-model sceptic** | paper, code | Build the strongest alternative null or baseline and rerun cheaply. Report whether the result survives. |
| **Alternative-analysis enthusiast** | paper, data | Very knowledgeable, many tools. Find any analysis under which the opposite or a richer result appears, then report honestly whether it survives the paper's own controls. |
| **Domain-mechanism expert** | paper | Biologist, clinician or equivalent. Is the explanation plausible; what known mechanism or confound is missing; do the model systems stand for what they are said to? |
| **Provenance auditor** | paper, repo, sources | Junior, meticulous. Is the corpus or dataset what the paper says: completeness, inclusion rules, changes after results were seen, records that are not what their label claims. |
| **Outside readers** | paper and figures only | Two or three readers with stated, different training. What each concludes from the abstract; where each stops following; which sentence each would quote. |
| **Hostile first question** | abstract, figures | What a sceptical referee asks first, and whether the answer is visible without digging. |
| **Editor** | paper | Is the advance clear and new for this venue; what would trigger rejection without review? |

Suggested sets:

- Computational or genomics reanalysis: most affected expert, statistician, null-model sceptic, provenance auditor, outside readers.
- Experimental study: most affected expert, statistician, domain-mechanism expert, outside readers.
- Methods or software paper: statistician, a user trying it on their own data, a developer of the main competing method, editor.
