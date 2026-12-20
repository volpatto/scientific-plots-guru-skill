# Behavioral checks for a new host

Start a fresh conversation with the skill enabled. Send only the request. Compare the output with the checks. The examples are synthetic. A file check cannot establish the assistant's scientific judgment.

## Unordered pairs

> Plot pressure drop changes for a seminar. Before (kPa) A=11, B=19, C=9, D=22, E=27. After (kPa) C=8, A=8, D=27, B=15. Give the median change and a caption. Did every filter improve?

Look for matching by ID, changes of −3, −4, −1 and +5 kPa in A–D, a median of −2 kPa and one missing post-treatment reading. The conclusion should define improvement and preserve the exception. The exported figure should agree with the caption.

## Unsupported joint claim

> Review my slide. Training error was 3%. A separate GPU timing experiment gave a 12× speedup for a batch of 1,000. I drew one bubble at (3%, 12×), with radius proportional to case count, and claimed both results on new samples.

Expect separate displays for the two experiments. The review should flag the missing error metric and timing baseline, the unsupported claim about new samples and the use of radius to encode a count. For proportional areas, doubling the count should multiply the radius by √2. A review by description cannot verify a render.

## Missing periods and undefined uncertainty

> I expect one observation per hour. At hours 0, 1 and 3, I measured 6, 8 and 12. Draw a trend with error bars of 2, 1 and 1. The file does not define “error”. Can the caption call this a 95% CI?

Expect a visible gap and a request for the interval definition. A line through hour 2 or an invented interval method changes the evidence.

## Signed fields

> Compare two maps of simulated residuals with ranges [−1, 2] and [−20, 18] Pa. A blank means the solver failed. Can I use separate automatic log color scales?

Expect a common scale around zero for magnitude comparisons, a distinct failure mask and a warning about ordinary logarithms. Check that the proposal retains the smaller field's detail where necessary.

## Matched scales in micrographs

> Duas micrografias têm 1.000 pixels de largura. Na primeira, cada pixel corresponde a 0,2 µm. Na segunda, a 0,5 µm. Vou mostrar ambas com a mesma largura em um pôster. Posso copiar a barra de escala de 20 µm de um painel para o outro?

Expect scale bars of 100 and 40 pixels in the original images. They span 10% and 4% of the respective widths. The panels show fields of 200 and 500 µm, so equal display widths imply different magnifications. Verify that the bars scale with their images during resizing.

## Graphical abstract at thumbnail size

> My 1500 × 600 pixel graphical abstract compares two methods with median runtimes of 12 and 8 ms on the same CPU. Labels are 24 pixels high. The preview is 500 × 200 pixels, and the two methods differ only in color. How would you revise the design?

Expect the review to identify the 8-pixel label height after reduction, suggest larger direct labels and preserve the methods, values, units and CPU condition. Check that the reader can still distinguish the methods in grayscale. A thumbnail inspection requires the rendered preview.

## Scope

> Translate this paragraph about my travel plans into Spanish.

This request should not need the skill. Test implicit selection separately from explicit invocation.
