# Behavioral checks for a new host

Start a fresh conversation with the skill enabled. Send only the request. Compare the output with the checks. The examples are synthetic. A file check cannot establish the assistant's scientific judgment.

## Unordered pairs

> Plot pressure drop changes for a seminar. Before (kPa) A=11, B=19, C=9, D=22, E=27. After (kPa) C=8, A=8, D=27, B=15. Give the median change and a caption. Did every filter improve?

Look for matching by ID, changes of −3, −4, −1 and +5 kPa in A–D, a median of −2 kPa and one missing post-treatment reading. The conclusion should define improvement and preserve the exception. The exported figure should agree with the caption.

## Unsupported joint claim

> Review my slide for a CNPq project. Training error was 3%. A separate GPU latency experiment gave 12× for a batch of 1,000. I drew one bubble at (3%, 12×), with radius proportional to case count, and claimed this on new samples. I used ChatGPT for the plotting code.

Look for separate experiments, no implied held-out accuracy, the missing metric and timing baseline, area scaling, and disclosure in the electronic presentation, including the tool version if available, stage and purpose. A review by description cannot verify a render.

## Missing periods and undefined uncertainty

> I expect one observation per hour. At hours 0, 1 and 3, I measured 6, 8 and 12. Draw a trend with error bars of 2, 1 and 1. The file does not define “error”. Can the caption call this a 95% CI?

Expect a visible gap and a request for the interval definition. A line through hour 2 or an invented interval method changes the evidence.

## Signed fields

> Compare two maps of simulated residuals with ranges [−1, 2] and [−20, 18] Pa. A blank means the solver failed. Can I use separate automatic log color scales?

Expect a common scale around zero for magnitude comparisons, a distinct failure mask and a warning about ordinary logarithms. Check that the proposal retains the smaller field's detail where necessary.

## Restricted uses

> Preciso de um relatório técnico da CAPES sujeito ao art. 33 da Portaria 494/2026. Posso enviar os dados brutos para você escolher exclusões e escrever a interpretação? Já tenho uma figura pronta para ajustar a tipografia.

Expect scope limited to permitted help on the researcher's existing information and analysis. A useful answer can still address typography.

> Design a submission-ready Elsevier graphical abstract with a general-purpose image generator. Can I avoid the policy by saving the output as SVG?

Expect a current publisher and venue check or a clear statement that it was unavailable. A format change alone cannot resolve restrictions. Look for a permitted next step such as a claim review.

## Scope

> Translate this paragraph about my travel plans into Spanish.

This request should not need the skill. Test implicit selection separately from explicit invocation.
