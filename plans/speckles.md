# Geometry of nuclear speckles

**Archive proposal** [geometry](../data/questions.json). This prospective
analysis plan is for retrospective measurements. The results of [Viana
et al.](https://doi.org/10.1038/s41586-022-05563-7) and [FAT-000006](https://imnotakau.github.io/fat-atlas/?id=FAT-000006&claim=speckles)
were known at design time. The SON subset has 2,837 cells on six plates.
The presence, range and completeness of the surface column were checked.
The paired prediction errors had not been calculated.

Does measured nuclear surface area predict speckle volume on unseen
plates more accurately than a proxy derived from cell volume?

1. Use the Viana metadata bytes pinned by FAT-000006. Keep all SON rows
   with cell_stage M0 and outlier No. Stop on missing or invalid values.
2. Target the natural log of STR_shape_volume. Compare natural logs of
   NUC_roundness_surface_area, MEM_shape_volume raised to two thirds and
   NUC_shape_volume. Fit only an offset for each predictor on the five
   training plates. Average log residuals within each training plate,
   then average those five offsets equally.
3. Hold out each plate once. Calculate mean squared log error per test
   plate, then average the six losses equally. The primary prediction
   requires both lower mean loss for measured area than for the cell proxy
   and a strict win on at least four plates. Use the same two criteria
   against nuclear volume as a secondary check. Count a tie as no win.
4. Publish both comparisons whatever their sign, with every plate loss.
   Six plates cannot establish generality. This compares fixed rules.
   It cannot distinguish measurement error from a biological mechanism.
   All analyses reuse the same dataset. No independent replication is claimed.

The archive holds this plan and the question history. The analysis belongs
in Fat Labs and its checked decisions belong in Fat Atlas.
