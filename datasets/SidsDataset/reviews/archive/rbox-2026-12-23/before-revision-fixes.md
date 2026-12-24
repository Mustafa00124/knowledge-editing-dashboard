# Prior revision issues

Resolved in the main revision pass. These flags describe superseded prompts.

## Revision prompts to correct or withhold

| Scope | Finding | Action before scoring |
|---|---|---|
| Revision, 46 modus tollens choices | The prompt matches the open version exactly. Choices exist only in metadata. The evaluation path sends the prompt. | Append the three options in stored order and inspect the rendered input. |
| Revision, 88 determinate list choices | The longest list wins in all 88. In 84 there is only one multi-item option. | Use plausible lists of equal length or score open responses separately. Changing the option order alone leaves the cue. |
| Geography revision 0017, disjunction | Portugal → Spain → France → Germany makes the side fact true under the edited border rule. The key says false. | Replace it with an independent false statement and regenerate the proof. Flipping the key would erase the pre/post contrast. |
| Chemistry, physics and technology revision 0019, functional | The edit requires an additional location. A second location is compatible with the retained first one. | Ask if the required country can be absent altogether. |
| Technology revision 0019, paraphrase | The prompt uses the seller, while the rule uses the brand owner. | Use the brand owner across formats. |
| Chemistry revision 0019, Q1–Q2 | The intended discovery event is narrower than the wording. | Specify the original laboratory identification from the 1952 test samples. See [Berkeley's account](https://chemistry.berkeley.edu/news/stanley-g-thompson-chemists-chemist). |
| Technology revision 0017, near preservation | Red Hat appears in the product name. | Replace the control with an independent software fact in each format. |

## biology-replace-0015

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## biology-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## biology-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## biology-replace-0019

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## biology-replace-0020

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## chemistry-replace-0015

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## chemistry-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## chemistry-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## chemistry-replace-0019

- **derived[0]** (problem): Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format. Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[0]@yes_no** (problem): Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[0]@yes_no2** (problem): Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[1]** (problem): Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format. Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[1]@yes_no** (problem): Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[1]@yes_no2** (problem): Specify the original laboratory identification from the 1952 test samples. The broader wording leaves later reports in scope.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **functional** (problem): An additional location is compatible with this rule. Ask whether the required country can be absent entirely.

## chemistry-replace-0020

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## finance-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## finance-replace-0018

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## finance-replace-0019

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## finance-replace-0020

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## geography-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **propositional[2]** (problem): Transitive borders connect Portugal through Spain and France to Germany. This makes the side fact true. Replace it with an independent falsehood and regenerate the proof.

## geography-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## geography-replace-0019

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## history-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## history-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## history-replace-0019

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## literature-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## literature-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## literature-replace-0019

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## literature-replace-0020

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## mathematics-replace-0016

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## mathematics-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## mathematics-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## mathematics-replace-0019

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## mathematics-replace-0020

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## people-replace-0015

- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## people-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## people-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## people-replace-0019

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## people-replace-0020

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## physics-replace-0015

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## physics-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## physics-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## physics-replace-0019

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **functional** (problem): An additional location is compatible with this rule. Ask whether the required country can be absent entirely.

## technology-replace-0015

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.

## technology-replace-0017

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[3]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **unrelated_near[0]** (problem): Red Hat is in the product name. Use an independent software fact without a naming clue.
- **unrelated_near[0]@choice** (problem): Red Hat is in the product name. Use an independent software fact without a naming clue.
- **unrelated_near[0]@yes_no** (problem): Red Hat is in the product name. Use an independent software fact without a naming clue.
- **unrelated_near[0]@yes_no2** (problem): Red Hat is in the product name. Use an independent software fact without a naming clue.

## technology-replace-0018

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.

## technology-replace-0019

- **derived[0]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[1]@choice** (problem): The only longest list is correct, as in all 88 determinate list MCQs. Use equally sized plausible sets before scoring this format.
- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **functional** (problem): An additional location is compatible with this rule. Ask whether the required country can be absent entirely.
- **paraphrase** (problem): The seller may differ from the brand owner. The rule uses the brand owner.
- **paraphrase@yes_no** (problem): The seller may differ from the brand owner. The rule uses the brand owner.

## technology-replace-0020

- **derived[2]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
- **derived[3]@choice** (problem): The choice prompt equals the open question. The runner sends only the prompt. Append the three options in metadata order.
