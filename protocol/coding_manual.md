# Coding manual: innovation disclosure in annual reports (v0.1, pre-validation)

## 1. Unit of analysis and eligible text

**Unit.** The unit of analysis is the sentence within the unified managerial narrative. The narrative covers:
- the business description and strategy;
- the discussion of performance;
- research and development.

**Excluded text.** Exclude financial tables, indexes, and repeated headers and footers.

**Stable scope.** The scope of the text is fixed in advance. It is not widened for one firm and narrowed for another because a firm has an attractive section on innovation.

**Duplicated text.** If the same text appears in two reports, use the primary source defined in advance and record the decision.

**Report language.** The English version of the report is used in the base application when it is available and consistent with the Arabic version. Arabic and English term frequencies are never mixed in a single measure.

## 2. Text processing

**Extraction.** Text that can be read by machine is extracted with `code/extract_sentences.py`. OCR is used only when needed, and the pages it produces are checked by hand.

**Checks.** Review sentence splitting, abbreviations (R&D) and numbers. Normalise characters and spacing without losing the context of each sentence.

**Files.** Keep the original file next to the cleaned version.

## 3. Innovation sentence (intensity ID)

**Definition.** An innovation sentence deals with the development of a product, service, process or applicable knowledge, with a clear link to the firm's own activity.

**Procedure.**
- The lexicon (`lexicon_v0.1.csv`) only *flags* candidate sentences. The context rules then decide.
- Words such as *new*, *digital* or *innovative* are not sufficient on their own.
- A sentence counts once, however many lexicon matches it contains.
- For each coded sentence, record the sentence number, the page and the reason for the coding decision.

**Formula.** ID = 100 × N_innovation / N_narrative.

## 4. Quality index (QUAL)

Each of the six dimensions in `quality_rubric.csv` receives one score:
- **0** if there is no disclosure;
- **1** if there is a specific description without traceable evidence;
- **2** if there is a specific description supported by evidence, such as a project name and stage, a spending amount, a count of outputs or a performance indicator.

Rules for scoring:
- General figures on company sales do not confer quality unless they are tied to the innovation activity described.
- The denominator is fixed: QUAL = total score / 12. Firms are therefore not rewarded for omitting categories.
- A score of zero means that no information was published. It does not mean that the firm does no innovation.

## 5. Illustrative (hypothetical) examples

These two sentences are invented for illustration. They are not quotations from any company in the sample.
- "We are a leading company in innovation." → **not** an innovation sentence, because it has no specific content.
- "This year we launched an upgraded product within a named development project." → qualifies after a context check. It may also support a quality score if traceable evidence is present.

## 6. Validation before use

1. **Training set.** Draw a training set of reports stratified by sector, year and text length. Adjust the lexicon and the decision rules on this set only.
2. **Lock.** Lock the lexicon and this manual before the independent validation set is examined.
3. **Double coding.** Have independent coders double-code part of the validation set. At least one coder must be blind to the values of Q.
4. **Reporting.** Report the following with `code/validation_metrics.py`:
   - precision, recall and F1 of the lexicon flag;
   - Cohen's kappa for the classification decisions;
   - weighted kappa for the ordinal quality scores;
   - the size of the validation set;
   - the class distribution;
   - how disagreements were resolved.
5. **Reliability claim.** Do not describe the coding as reliable until these statistics have actually been computed.
