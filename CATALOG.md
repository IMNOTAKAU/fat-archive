# Nuclear size, growth and cell-cycle timing

This collection separates published observations, reasoning from models and Fat decisions. Several checks can reuse one experiment. Open the linked evidence before interpreting a verdict.

[Next tests](#next-tests) · [Connections](#connections) · [Source papers](#source-papers) · [Fat checks](#fat-checks)

[Completed tests](#completed-tests)

## Next tests

These are proposals. Ready means the named measurements are available. Order within each group is editorial. No proposal counts as a result.

### Does the first-hour shape forecast consistently beat a median baseline?

**Ready** · The original decision depends on the comparator. A model that predicts a mean may be poorly matched to absolute error.

Fit a median regression using only the first-hour shape features. Keep the nine well splits and compare against training medians. Label reuse of these data exploratory.

A gain across both wells and cells would motivate an external test. A gain only under equal well weights would flag sensitivity to sampling.

**Inputs** · The two pinned label slices. Fresh wells are needed for confirmation.

[FAT-000007/primary-confirmed](#FAT-000007-primary-confirmed) · [FAT-000007/median-1h](#FAT-000007-median-1h) · [FAT-000007/per-track-norm](#FAT-000007-per-track-norm)

### Is there a sister-specific timing signal beyond size and time of formation?

**Needs data** · The rule transferred within one study, but kinship in the third movie is unknown. The RPE1 movies cannot supply the missing labels.

Compare the locked one-hour rule in verified sisters and time- and position-matched nonrelatives in independent 3D movies. Keep each movie intact.

An advantage confined to sisters would favor a family-specific component. Comparable errors would favor a general size association.

**Inputs** · Independent 3D movies with parent IDs and envelope events. Follow the published sister plan for the primary replication.

[dixon-sisters](#dixon-sisters) · [FAT-000004/order-both](#FAT-000004-order-both) · [FAT-000005/transfer-error](#FAT-000005-transfer-error) · [FAT-000007/primary-confirmed](#FAT-000007-primary-confirmed)

### Does the maternal timing gain survive changing the sampled families?

**Needs data** · An observed gain with wide intervals is different from an unestimable grandmother model.

In an independent lineage series, compare size and time alone with a model adding maternal duration. Hold out entire movies and refit after family resampling.

An interval wholly above zero supports incremental prediction. A crossing interval leaves the effect unresolved.

**Inputs** · Additional complete families across independent movies.

[dixon-mothers](#dixon-mothers) · [FAT-000004/memory-both](#FAT-000004-memory-both) · [FAT-000004/confidence-both](#FAT-000004-confidence-both) · [FAT-000004/grandmother-both](#FAT-000004-grandmother-both)

### Does size predict time remaining equally well across cell-cycle phases?

**Needs data** · G1 and S–G2 associations differ across cell types. Growth duration is another endpoint.

Evaluate phase-specific relationships with the same measurements across held-out cell lines. Compare the difference directly.

A reproducible interaction would argue against pooling phases. An uncertain interaction would leave the distinction open.

**Inputs** · Comparable phase annotations and volumes across independent lines.

[cadart-g1](#cadart-g1) · [cadart-ht29](#cadart-ht29) · [cadart-hela](#cadart-hela) · [dixon-duration](#dixon-duration)

### Will the area rule survive independent segmentation and a new cell line?

**Needs data** · The same six plates appear in the earlier analysis. Their agreement cannot rule out shared segmentation error.

Use independently segmented images and compare the locked rules on held-out acquisition batches. Keep the original slope restrictions.

A reversal under new segmentation would limit transfer. Consistent gains across batches would motivate testing other cell lines.

**Inputs** · Independent paired surface, cell volume, nuclear volume and speckle measurements.

[viana-speckles](#viana-speckles) · [FAT-000006/speckles](#FAT-000006-speckles) · [FAT-000009/proxy-both](#FAT-000009-proxy-both) · [FAT-000009/volume-both](#FAT-000009-volume-both)

## Completed tests

### Does measured nuclear surface area predict speckle volume better than the cell-volume proxy?

The paper and replay used different size predictors on the same source. Their agreement cannot distinguish geometry from a size proxy.

Across 2,837 cells, measured nuclear surface area lowered mean squared log error by 37.35% versus the two-thirds power of cell volume. It won on all six held-out plates. These data overlap FAT-000006.

[viana-speckles](#viana-speckles) · [FAT-000006/speckles](#FAT-000006-speckles) · [FAT-000006/bulk-rule](#FAT-000006-bulk-rule) · [Locked plan](https://github.com/IMNOTAKAU/fat-archive/blob/39b1e80397566d26a0b9f35fe1235957b3f3f001/plans/speckles.md) · [FAT-000009/proxy-both](#FAT-000009-proxy-both)

## Connections

- [cadart-ht29](#cadart-ht29) → [cadart-hela](#cadart-hela) · Same phase and measurement, different lines. The direct difference between lines needs its own test.
- [cadart-g1](#cadart-g1) → [cadart-ht29](#cadart-ht29) · Whole-cell size predicted timing differently across phases.
- [cooper-averages](#cooper-averages) → [dixon-time](#dixon-time) · Case mix can obscure a single-cell relationship. The model and observation address different scales.
- [dixon-pooled](#dixon-pooled) → [dixon-time](#dixon-time) · Same observations, reanalysed by colony time. Do not treat these results as two replications.
- [dixon-time](#dixon-time) → [dixon-duration](#dixon-duration) · Growth rate and growth duration responded differently to stratification.
- [pennacchio-clock](#pennacchio-clock) → [dixon-expansion](#dixon-expansion) · Envelope breakdown, rounding, formation and growth onset are different events.
- [bermudez-area](#bermudez-area) → [FAT-000004/direction](#FAT-000004-direction) · A 2D rank measured over six hours cannot establish the 3D timing claim.
- [dixon-sisters](#dixon-sisters) → [FAT-000004/direction](#FAT-000004-direction) · Same two colonies. Ordering and correlation answer distinct questions.
- [dixon-duration](#dixon-duration) → [FAT-000005/transfer-error](#FAT-000005-transfer-error) · Dixon already analyzed this movie. The frozen coefficient is a new analysis of existing observations.
- [dixon-mothers](#dixon-mothers) → [FAT-000004/memory-both](#FAT-000004-memory-both) · A mother-daughter correlation and incremental forecast accuracy are different quantities.
- [FAT-000004/memory-both](#FAT-000004-memory-both) → [FAT-000004/confidence-both](#FAT-000004-confidence-both) · Both observed improvements were positive. Both family-resampled intervals include zero.
- [FAT-000004/grandmother-both](#FAT-000004-grandmother-both) → [FAT-000004/memory-both](#FAT-000004-memory-both) · Only four pairs have a complete grandmother history. The two-generation result cannot fill the gap.
- [FAT-000004/size-both](#FAT-000004-size-both) → [FAT-000005/transfer-error](#FAT-000005-transfer-error) · The third colony tests the fixed size rule in pairs of unknown kinship, not independent sister replication.
- [FAT-000004/order-both](#FAT-000004-order-both) → [FAT-000007/primary-confirmed](#FAT-000007-primary-confirmed) · Reporter shapes and cycle timing do not measure nuclear volume or sibling order.
- [viana-speckles](#viana-speckles) → [FAT-000006/speckles](#FAT-000006-speckles) · Surface area and a two-thirds power of cell volume can agree without being interchangeable.
- [pennacchio-ratio](#pennacchio-ratio) → [FAT-000006/nucleus](#FAT-000006-nucleus) · A cross-sectional scaling estimate does not constrain every instant of division.
- [FAT-000007/primary-confirmed](#FAT-000007-primary-confirmed) → [FAT-000007/median-1h](#FAT-000007-median-1h) · The planned mean comparison passed. The added median comparison was inconclusive.
- [FAT-000007/raw-beats-shape-ci](#FAT-000007-raw-beats-shape-ci) → [FAT-000007/per-track-norm](#FAT-000007-per-track-norm) · Full-track scaling may expose future values. Feature sets also differ, so the gap cannot be assigned to leakage alone.
- [viana-speckles](#viana-speckles) → [FAT-000009/proxy-both](#FAT-000009-proxy-both) · The paper compared variance contributions. The follow-up predicted volume on held-out plates.
- [FAT-000006/speckles](#FAT-000006-speckles) → [FAT-000009/proxy-both](#FAT-000009-proxy-both) · The new test directly compared measured area against the proxy that won the earlier comparison.

## Source papers

### Cooper (2004)

[Control and maintenance of mammalian cell size](https://doi.org/10.1186/1471-2121-5-35)

<a id="cooper-averages"></a>

**Can a population average recover the single-cell growth curve?**

The model gives a counterexample to inferring an individual growth law from an unsynchronized population. This is an identifiability argument, not measurements from another cohort.

[Cooper · Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC524481/#F5) · Model of unsynchronized cells · model · model

<a id="cooper-model"></a>

**Can a stable size distribution identify the growth law?**

Both linear and exponential growth can preserve size under the modeled division rules. A stable endpoint alone cannot distinguish the two trajectories.

[Cooper · Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC524481/#F1) · Conceptual mammalian growth models · model · model

### Cadart (2018)

[Size control in mammalian cells involves modulation of both growth rate and cell cycle duration](https://doi.org/10.1038/s41467-018-05393-0)

<a id="cadart-g1"></a>

**Do cells born larger spend less time in G1?**

Birth volume and G1 duration were negatively associated in both lines. Cell volume and nuclear volume are different measurements.

[Cadart · Fig. 4c–f](https://pmc.ncbi.nlm.nih.gov/articles/PMC6095894/#Fig4) · HT29 and HeLa cells, whole-cell volume · reported · supported

<a id="cadart-hela"></a>

**Does greater volume at G1/S predict a shorter S–G2 interval?**

The authors reported a negative association in HeLa. The result differs across cell lines even for the same endpoint.

[Cadart · Fig. 5c](https://pmc.ncbi.nlm.nih.gov/articles/PMC6095894/#Fig5) · HeLa, cell volume at G1/S · reported · supported

<a id="cadart-ht29"></a>

**Does greater volume at G1/S predict a shorter S–G2 interval?**

The authors detected no correlation in HT29. Failure to detect an association does not establish a zero effect.

[Cadart · Fig. 5a](https://pmc.ncbi.nlm.nih.gov/articles/PMC6095894/#Fig5) · HT29, cell volume at G1/S · reported · inconclusive

### Viana (2023)

[Integrated intracellular organization and its variations in human iPS cells](https://doi.org/10.1038/s41586-022-05563-7)

<a id="viana-speckles"></a>

**Which nuclear measurement explains unique variation in speckle volume?**

Nuclear surface area contributed more unique information than nuclear volume. A cross-sectional variance decomposition does not establish prediction on unseen plates.

[Viana · Extended Data Fig. 8a](https://pmc.ncbi.nlm.nih.gov/articles/PMC9834050/#Fig13) · WTC-11 iPS cells, 3D segmentations · reported · supported

### Pennacchio (2024)

[N2FXm, a method for joint nuclear and cytoplasmic volume measurements, unravels the osmo-mechanical regulation of nuclear volume in mammalian cells](https://doi.org/10.1038/s41467-024-45168-4)

<a id="pennacchio-clock"></a>

**Can the gap between nuclear breakdown and cell rounding be resolved precisely?**

The authors estimated an order and approximate lag but could not separate the two events precisely. The imaging interval limited the timing resolution.

[Pennacchio · Fig. 2a–c and accompanying text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10850064/#Fig2) · Mammalian cells, ten-minute sampling · reported · inconclusive

<a id="pennacchio-ratio"></a>

**Is the nucleus-to-cytoplasm volume ratio constant across division?**

The ratio differed between pre-breakdown and post-expansion measurements in all five lines. A constant ratio across division is a stronger claim than correlation between sizes.

[Pennacchio · Fig. 2d–e](https://pmc.ncbi.nlm.nih.gov/articles/PMC10850064/#Fig2) · Five mammalian cell lines across division · reported · contradicted

### Bermudez (2025)

[Regulation of chromatin modifications through coordination of nucleus size and epithelial cell morphology heterogeneity](https://doi.org/10.1038/s42003-025-07677-w)

<a id="bermudez-area"></a>

**Does nuclear area after division carry information six hours later?**

Nuclear areas at the two times were positively associated across 116 observations. This tests area persistence, not 3D volume or breakdown order.

[Bermudez · Fig. 2E](https://pmc.ncbi.nlm.nih.gov/articles/PMC11842846/#Fig2) · MDCK epithelial cells, projected nuclear area · reported · supported

### Dixon (2025)

[Colony context and size-dependent compensation mechanisms give rise to variations in nuclear growth trajectories](https://doi.org/10.1016/j.cels.2025.101265)

<a id="dixon-duration"></a>

**Do larger nuclei at growth onset spend less time in the growth phase?**

The inverse relationship persisted across colony times. Growth duration is measured from a fitted transition, not a common observation time.

[Dixon · Fig. 6B and 6D](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F6) · WTC-11 iPS cells, three colonies · reported · supported

<a id="dixon-expansion"></a>

**Does the nuclear volume trajectory have distinct early and later phases?**

The authors separated a rapid expansion from slower growth in their analysis of 1,166 trajectories. Setting the clock by growth onset can assign sisters different observation frames.

[Dixon · Fig. 4A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F4) · WTC-11 iPS cells, three colonies · reported · supported

<a id="dixon-mothers"></a>

**Do mother and daughter growth durations resemble each other more than local controls?**

The reported mother-daughter correlation was 0.19 compared with −0.09 among controls. Pairwise similarity need not improve a forecast once early size and observation time are known.

[Dixon · Fig. 7G and 7H](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F7) · WTC-11 iPS cells, parent and offspring pairs · reported · supported

<a id="dixon-pooled"></a>

**Do larger nuclei initially show higher average growth rates in pooled observations?**

The pooled Pearson correlation was positive at 0.33. Colony composition and elapsed time both changed.

[Dixon · Fig. 6B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F6) · WTC-11 iPS cells pooled over three colonies · reported · supported

<a id="dixon-sisters"></a>

**Are growth durations more similar between sisters than matched neighbours?**

Reported correlations were 0.41 for sisters and 0.15 for matched controls. Correlation of durations does not tell which sister reaches breakdown first.

[Dixon · Fig. 7F and 7H](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F7) · WTC-11 iPS cells, sibling and matched local pairs · reported · supported

<a id="dixon-time"></a>

**Does the pooled size and growth-rate relationship survive accounting for colony time?**

The authors attributed the pooled relationship mainly to time trends in the large colony. The authors documented a mixing effect. This does not identify its biological cause.

[Dixon · Fig. 6C and supplementary Fig. S11B](https://pmc.ncbi.nlm.nih.gov/articles/PMC12221235/#F6) · Same observations, stratified by colony and time · reported · contradicted

## Fat checks

Each claim links to its rule and measurements. A composite counts as a logical check, never another observation. A contradicted claim missed its stated rule. Inconclusive includes missing measurements and intervals spanning zero.

### FAT-000004 · Does the sister with the larger nucleus reach breakdown first more often in both colonies?

Measured one hour after both nuclei formed, the larger nucleus reached breakdown first in 73 of 114 and 85 of 137 decisive pairs. These two human stem cell colonies form a single discovery sample.

Two colonies from the same study. The gap bands were selected during exploration.

[Study and replay](https://github.com/IMNOTAKAU/fat-labs/tree/aa61e09aa4ea4ef75d32a3a81a3b91614776060f/studies/sisters) · [Archived report](data/FAT-000004.json)

- <a id="FAT-000004-combined-both"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=combined-both) · Both colonies. Adding position and maternal duration together beat the baseline. (composite)
- <a id="FAT-000004-combined-medium"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=combined-medium) · Medium colony. Adding position and maternal duration together beat the baseline. (rule-missed)
- <a id="FAT-000004-combined-small"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=combined-small) · Small colony. Adding position and maternal duration together beat the baseline. (rule-missed)
- <a id="FAT-000004-confidence-both"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=confidence-both) · Both colonies. The interval for the maternal improvement lies above zero. (composite)
- <a id="FAT-000004-confidence-medium"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=confidence-medium) · Medium colony. The interval for the maternal improvement lies above zero. (uncertainty)
- <a id="FAT-000004-confidence-small"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=confidence-small) · Small colony. The interval for the maternal improvement lies above zero. (uncertainty)
- <a id="FAT-000004-direction"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=direction) · Across both movies the larger nucleus reached breakdown first in more than half of decisive pairs. (rule-met)
- <a id="FAT-000004-family-range"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=family-range) · The lower end of the family bootstrap interval for that fraction exceeds half. (rule-met)
- <a id="FAT-000004-grandmother-both"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=grandmother-both) · Both colonies. Grandmaternal duration improved on the maternal model. (insufficient-history)
- <a id="FAT-000004-grandmother-medium"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=grandmother-medium) · Medium colony. Grandmaternal duration improved on the maternal model. (insufficient-history)
- <a id="FAT-000004-grandmother-small"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=grandmother-small) · Small colony. Grandmaternal duration improved on the maternal model. (insufficient-history)
- <a id="FAT-000004-individual-both"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=individual-both) · Both colonies. Position differences improved on size alone within pairs. (composite)
- <a id="FAT-000004-individual-medium"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=individual-medium) · Medium colony. Position differences improved on size alone within pairs. (rule-met)
- <a id="FAT-000004-individual-small"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=individual-small) · Small colony. Position differences improved on size alone within pairs. (rule-missed)
- <a id="FAT-000004-memory-both"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=memory-both) · Both colonies. Adding maternal duration reduced pair mean error. (composite)
- <a id="FAT-000004-memory-medium"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=memory-medium) · Medium colony. Adding maternal duration reduced pair mean error. (rule-met)
- <a id="FAT-000004-memory-small"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=memory-small) · Small colony. Adding maternal duration reduced pair mean error. (rule-met)
- <a id="FAT-000004-middle"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=middle) · The larger nucleus led in a majority of decisive pairs from 5% to under 10%. (rule-met)
- <a id="FAT-000004-near"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=near) · The larger nucleus led in a majority of decisive pairs below a 5% gap. (rule-missed)
- <a id="FAT-000004-order-both"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=order-both) · Both colonies. The larger nucleus reached breakdown first in a majority of decisive pairs. (composite)
- <a id="FAT-000004-order-medium"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=order-medium) · Medium colony. The larger nucleus reached breakdown first in a majority of decisive pairs. (rule-met)
- <a id="FAT-000004-order-small"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=order-small) · Small colony. The larger nucleus reached breakdown first in a majority of decisive pairs. (rule-met)
- <a id="FAT-000004-place-both"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=place-both) · Both colonies. Position outperformed maternal duration for pair mean timing. (composite)
- <a id="FAT-000004-place-medium"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=place-medium) · Medium colony. Position outperformed maternal duration for pair mean timing. (rule-missed)
- <a id="FAT-000004-place-small"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=place-small) · Small colony. Position outperformed maternal duration for pair mean timing. (rule-missed)
- <a id="FAT-000004-simultaneous"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=simultaneous) · The direction also exceeds half when both sisters formed in the same frame. (rule-met)
- <a id="FAT-000004-size-both"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=size-both) · Both colonies. Volume gap reduced timing error versus predicting a tie. (composite)
- <a id="FAT-000004-size-medium"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=size-medium) · Medium colony. Volume gap reduced timing error versus predicting a tie. (rule-met)
- <a id="FAT-000004-size-small"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=size-small) · Small colony. Volume gap reduced timing error versus predicting a tie. (rule-met)
- <a id="FAT-000004-wide"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000004&claim=wide) · The larger nucleus led in a majority of decisive pairs at or above a 10% gap. (rule-met)

### FAT-000005 · Did the sister-cell timing rule predict breakdown times in a third colony?

In 134 pairs formed in the same frame, the frozen volume rule reduced mean absolute error from 158 to 135 minutes. Kinship is unknown. This tests transfer within the same study.

A distinct movie from the same source. Cells matched by formation frame can be relatives.

[Study and replay](https://github.com/IMNOTAKAU/fat-labs/tree/7b9258d433111ed690554c25bd680d6891129d15/studies/transfer) · [Archived report](data/FAT-000005.json)

- <a id="FAT-000005-transfer-all"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000005&claim=transfer-all) · Both directional predictions and the primary timing prediction held in this movie. (composite)
- <a id="FAT-000005-transfer-error"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000005&claim=transfer-error) · The frozen volume rule reduced mean absolute timing error in minutes compared with predicting simultaneous nuclear breakdown. (rule-met)
- <a id="FAT-000005-transfer-order"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000005&claim=transfer-order) · The larger nucleus reached breakdown first in more than half of decisive pairs. (rule-met)
- <a id="FAT-000005-transfer-rematch"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000005&claim=transfer-rematch) · Even the smallest reduction in mean absolute error across 100 alternative pairings was positive. (rule-met)
- <a id="FAT-000005-transfer-wide"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000005&claim=transfer-wide) · At gaps of at least 10%, the larger nucleus led in more than half of decisive pairs. (rule-met)

### FAT-000006 · Does proportional scaling beat two-thirds scaling for most bulk cell structures?

Across 202,847 human cells on 412 plates, 4 of 12 structures favored proportional scaling, 2 favored two-thirds scaling and 6 were unresolved. The rule required at least 7 clear proportional wins.

One donor line. A win between two fixed exponents does not identify the true exponent.

[Study and replay](https://github.com/IMNOTAKAU/fat-labs/tree/3a65bbe2c721fdddd53ee77ef6878fcd97e3a750/studies/scaling) · [Archived report](data/FAT-000006.json)

- <a id="FAT-000006-assigned-map"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=assigned-map) · Every structure class follows the scaling law assigned to it in advance. (composite)
- <a id="FAT-000006-bulk-rule"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=bulk-rule) · For more than half of 12 bulk structures, the 95% interval favors proportional over two-thirds scaling on unseen plates. (rule-missed)
- <a id="FAT-000006-centrioles"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=centrioles) · A constant volume beats two-thirds scaling for centrioles on unseen plates. (uncertainty)
- <a id="FAT-000006-endosomes"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=endosomes) · Proportional scaling beats two-thirds scaling for endosomes on unseen plates. (uncertainty)
- <a id="FAT-000006-er-sec61b"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=er-sec61b) · Proportional scaling beats two-thirds scaling for the ER marked by Sec61 beta on unseen plates. (rule-missed)
- <a id="FAT-000006-er-serca2"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=er-serca2) · Proportional scaling beats two-thirds scaling for the ER marked by SERCA2 on unseen plates. (uncertainty)
- <a id="FAT-000006-golgi"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=golgi) · Proportional scaling beats two-thirds scaling for the Golgi on unseen plates. (uncertainty)
- <a id="FAT-000006-histones"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=histones) · Proportional scaling beats two-thirds scaling for histones on unseen plates. (uncertainty)
- <a id="FAT-000006-lysosomes"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=lysosomes) · Proportional scaling beats two-thirds scaling for lysosomes on unseen plates. (uncertainty)
- <a id="FAT-000006-microtubules"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=microtubules) · Proportional scaling beats two-thirds scaling for microtubules on unseen plates. (rule-met)
- <a id="FAT-000006-mitochondria"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=mitochondria) · Proportional scaling beats two-thirds scaling for mitochondria on unseen plates. (rule-met)
- <a id="FAT-000006-nuclear-envelope"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=nuclear-envelope) · Two-thirds scaling beats proportional scaling for the nuclear envelope on unseen plates. (rule-met)
- <a id="FAT-000006-nucleoli-dfc"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=nucleoli-dfc) · Proportional scaling beats two-thirds scaling for the nucleolar dense fibrillar component on unseen plates. (rule-met)
- <a id="FAT-000006-nucleoli-gc"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=nucleoli-gc) · Proportional scaling beats two-thirds scaling for the nucleolar granular component on unseen plates. (rule-met)
- <a id="FAT-000006-nucleus"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=nucleus) · Proportional scaling beats two-thirds scaling for the nucleus on unseen plates. (rule-met)
- <a id="FAT-000006-peroxisomes"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=peroxisomes) · Proportional scaling beats two-thirds scaling for peroxisomes on unseen plates. (uncertainty)
- <a id="FAT-000006-plasma-membrane"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=plasma-membrane) · Two-thirds scaling beats proportional scaling for the plasma membrane on unseen plates. (missing-measurement)
- <a id="FAT-000006-speckles"></a>[contradicted](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=speckles) · Proportional scaling beats two-thirds scaling for nuclear speckles on unseen plates. (rule-missed)

### FAT-000007 · Does first-hour fluorescence shape improve on a mean forecast of cell-cycle timing?

Across nine held-out wells, mean absolute error fell by 5.71 minutes versus the training mean. The two largest wells worsened. A post hoc comparison with the training median was inconclusive.

Complete cycles only. No 3D nuclear volumes or linked sisters. Well scores share training data.

[Study and replay](https://github.com/IMNOTAKAU/fat-labs/tree/aeaf549a7d80801df323792d6100db77695ea117/studies/clocks) · [Archived report](data/FAT-000007.json)

- <a id="FAT-000007-median-1h"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=median-1h) · Post hoc. The interval for the one-hour advantage over the training median is above zero. (uncertainty)
- <a id="FAT-000007-median-2h"></a>[inconclusive](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=median-2h) · Post hoc. The interval for the two-hour advantage over the training median is above zero. (uncertainty)
- <a id="FAT-000007-per-track-norm"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=per-track-norm) · More than 95% of tracks hit min 0 and max 1 within 1e-6 in both FUCCI channels over the full cycle. (rule-met)
- <a id="FAT-000007-primary-confirmed"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=primary-confirmed) · First-hour shape passed the four planned checks against the training mean across nine wells. (composite)
- <a id="FAT-000007-raw-beats-shape-ci"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=raw-beats-shape-ci) · The interval favors full-track-normalized levels over shape for the first hour. This comparison cannot isolate leakage. (rule-met)
- <a id="FAT-000007-shape-2h-beats-base-ci"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=shape-2h-beats-base-ci) · Using the first two hours, the affine-invariant shape model lowers mean well MAE with 95% CI above zero. (rule-met)
- <a id="FAT-000007-shape-beats-base-ci"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=shape-beats-base-ci) · The 95% well-bootstrap interval for mean 1-hour affine-invariant MAE reduction lies above zero. (rule-met)
- <a id="FAT-000007-shape-beats-base-mean"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=shape-beats-base-mean) · Across 9 held-out wells, the affine-invariant 1-hour shape model lowers mean well MAE versus baseline. (rule-met)
- <a id="FAT-000007-shape-majority-wells"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=shape-majority-wells) · The affine-invariant 1-hour shape model beats the baseline in more than half of the 9 held-out wells. (rule-met)
- <a id="FAT-000007-shape-test-well"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000007&claim=shape-test-well) · On designated control well 0303, the affine-invariant 1-hour shape model beats the baseline. (rule-met)

### FAT-000009 · Does nuclear surface area predict speckle volume better than a cell-size proxy?

Across 2,837 cells, measured nuclear surface area lowered mean squared log error by 37.35% versus the two-thirds power of cell volume. It won on all six held-out plates. These data overlap FAT-000006.

Within one dataset. Fixed slopes and shared segmentation errors limit interpretation.

[Study and replay](https://github.com/IMNOTAKAU/fat-labs/tree/ef9c4227b7e31c99d6e35b0ce6c7987622f836e4/studies/speckles) · [Archived report](data/FAT-000009.json)

- <a id="FAT-000009-proxy-both"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000009&claim=proxy-both) · Nuclear surface area beat the cell proxy on mean loss and on a majority of plates. (composite)
- <a id="FAT-000009-proxy-error"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000009&claim=proxy-error) · Nuclear surface area lowered mean loss versus cell volume raised to the two-thirds power. (rule-met)
- <a id="FAT-000009-proxy-plates"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000009&claim=proxy-plates) · Nuclear surface area beat the cell proxy on at least four of six plates. (rule-met)
- <a id="FAT-000009-volume-both"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000009&claim=volume-both) · Nuclear surface area beat nuclear volume on mean loss and on a majority of plates. (composite)
- <a id="FAT-000009-volume-error"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000009&claim=volume-error) · Nuclear surface area lowered mean loss versus nuclear volume. (rule-met)
- <a id="FAT-000009-volume-plates"></a>[supported](https://imnotakau.github.io/fat-atlas/?id=FAT-000009&claim=volume-plates) · Nuclear surface area beat nuclear volume on at least four of six plates. (rule-met)
