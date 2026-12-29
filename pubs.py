"""Publications shown on publications.html.

One dict per paper, listed newest first within each group. Fields:
  group:   "Accepted", "Under review & preprints", "In preparation", or a year like "2026"
  role:    "first", "cofirst", "cocorr" or "" (co-author) -> colored tag and filters
  title, authors (HTML; put your name in <b>), venue (HTML), link (or None), note (optional),
  linklabel (optional button text, default "Paper"). Papers without a link show their status instead.
Edit here, then run python3 build.py.
"""

ROLES = {
    "first": "First author",
    "cofirst": "Co-first author",
    "cocorr": "Co-corresponding author",
}

# Order in which the groups appear on the page.
GROUPS = ["Accepted", "Under review & preprints", "In preparation", "2026", "2025", "2024", "2023", "2022"]

PUBS = [
    dict(group="Accepted", role="cofirst",
         title="Airborne Fungal Spores with Contrasting Surface Sodium and Fatty Acid Cytoplasm Alter Cloud Properties",
         authors="Cheng, Z.*, <b>Zhang, Y.*</b>, et al.",
         venue="<i>Science Advances</i>", link=None),
    dict(group="Accepted", role="cocorr",
         title="Cross-boundary Transport of Respirable Pollen Fragments Sustains an Overlooked Component of Atmospheric Pollen",
         authors="Zhang, H., Maki, T., Song, C., Crawford, I., Makra, L., <b>Zhang, Y.*</b>, Leung, D., Marczylo, E., "
                 "Zheng, Z., Gallagher, M., &amp; Topping, D.",
         venue="<i>Science Advances</i>", link=None),
    dict(group="Accepted", role="first",
         title="Airborne Pollen Responses to Global Environmental Change",
         authors="<b>Zhang, Y.</b>, Zhang, H., Makra, L., Steiner, A., Levetin, E., Beggs, P.J., Emmerson, K.M., "
                 "Anderegg, W.R.L., Barth, M., Barrionuevo, L.B., Berman, D., Mardones, P., Matuvhunye, T., Oh, J.-W., "
                 "Peter, J., Ramón, G.D., Rojo, J., Topping, D.O., Sofiev, M., Ziska, L.H.",
         venue="<i>Nature Reviews Earth &amp; Environment</i>", link=None, note="Invited by the Chief Editor"),

    dict(group="Under review & preprints", role="",
         title="Nanoplastics are a small but emerging perturbation to global warm clouds",
         authors="Jiang, F., Coe, H., Chan, A. W. H., Connolly, P., Liu, D., Li, W., Zhang, Yanxu, Liu, X., "
                 "Lee, A. K. Y., <b>Zhang, Y.</b>, Ching, J., and Zheng, Z.",
         venue="<i>Nature Climate Change</i>, under review", link=None),
    dict(group="Under review & preprints", role="",
         title="NOAA Global Systems Laboratory experimental pollen forecasting using the Pollen Emissions for Climate "
               "Models (PECM) with the Rapid-Refresh coupled to Chemistry (RAP-Chem) model",
         authors="Schnell, J., Steiner, A., Ahmadov, R., <b>Zhang, Y.</b>, Subba, T., Campbell, A., Allan, N. T., "
                 "Kayastha, S., Fowler, D., &amp; Robinson, G.",
         venue="<i>Atmospheric Chemistry and Physics</i>, preprint, EGUsphere-2026-6663 · 2026",
         link="https://doi.org/10.5194/egusphere-2026-6663", linklabel="Preprint"),
    dict(group="Under review & preprints", role="",
         title="Atmospheric Microplastics",
         authors="Brasseur, G., <b>Zhang, Y.</b>, &amp; Yang, S.",
         venue="<i>Terrestrial Atmospheric Aerosols</i> (ISTE Science Collection), under review", link=None),

    dict(group="In preparation", role="cofirst",
         title="Investigating the Impacts of Solar Radiation Modification on Ecosystem Emission and Public Health",
         authors="<b>Zhang, Y.*</b>, Leung, D.*, et al.", venue="In preparation", link=None),
    dict(group="In preparation", role="cofirst",
         title="Incorporating pollen emission and atmosphere processes in CESM 3",
         authors="Leung, D.*, <b>Zhang, Y.*</b>, et al.", venue="In preparation", link=None),
    dict(group="In preparation", role="first",
         title="How does Solar Geoengineering alter Pollen Concentration and Seasonal Allergies",
         authors="<b>Zhang, Y.</b>, et al.", venue="In preparation", link=None),

    dict(group="2026", role="first",
         title="Soot, Dust, and Biogenic Aerosol Emissions and Transfers",
         authors="<b>Zhang, Y.</b>, Leung, D., Lojko, A.",
         venue="<i>Reference Module in Earth Systems and Environmental Sciences</i>, Elsevier, ISBN 9780124095489 · 2026",
         link="https://doi.org/10.1016/B978-0-443-15748-6.00076-9"),
    dict(group="2026", role="first",
         title="Advancing airborne pollen mapping with integrated ground and satellite observations",
         authors="<b>Zhang, Y.</b>, Liu, Y., Zhu, K., Yu, H., Tan, Q., and Steiner, A.",
         venue="<i>Remote Sensing of Environment</i>, 335, 115291 · 2026", link="https://doi.org/10.1016/j.rse.2026.115291"),
    dict(group="2026", role="",
         title="Dust and Primary Biological Aerosol Particles (PBAP) Effects on Sea Breeze Systems over Houston",
         authors="Du, Q., <b>Zhang, Y.</b>, Pettersen, C., Posselt, D., Smalley, M., Storer, R., and Steiner, A.",
         venue="<i>JGR: Atmospheres</i>, 131, e2026JD047979 · 2026", link="https://doi.org/10.1029/2026JD047979"),

    dict(group="2025", role="",
         title="Lidar-based observations of pollen above a mixed hardwood forest in the United States",
         authors="Steiner, A., Wozniak, M., <b>Zhang, Y.</b>, Ault, A., Kort, E., DeCola, P., Lersch, T., Casuccio, G., "
                 "Reilly, K.",
         venue="<i>JGR: Atmospheres</i>, 130(24), e2025JD044361 · 2025", link="https://doi.org/10.1029/2025JD044361"),

    dict(group="2024", role="first",
         title="Effects of pollen on hydrometeors and precipitation in a convective system",
         authors="<b>Zhang, Y.</b>, Subba, T., Matthews, B., Pettersen, C., Brooks, S., and Steiner, A.",
         venue="<i>JGR: Atmospheres</i>, 129, e2023JD039891 · 2024", link="https://doi.org/10.1029/2023JD039891"),
    dict(group="2024", role="",
         title="Student Interest Drives Modernization of Climate Science Curriculum: Engaging with Community Partners "
               "outside the Classroom",
         authors="Dacic, N., Lojko, A., <b>Zhang, Y.</b>, Yang, E., Whitcomb, M., Bassis, J., &amp; Rood, R. B.",
         venue="<i>Bulletin of the American Meteorological Society</i>, 105(12), E2249–E2262 · 2024",
         link="https://journals.ametsoc.org/view/journals/bams/105/12/BAMS-D-23-0007.1.xml"),

    dict(group="2023", role="",
         title="Simulating the Transport and Rupture of Pollen in the Atmosphere",
         authors="Subba, T., <b>Zhang, Y.</b>, and Steiner, A.",
         venue="<i>Journal of Advances in Modeling Earth Systems</i> · 2023", link="https://doi.org/10.1029/2022MS003329"),

    dict(group="2022", role="first",
         title="Projected climate-driven changes in pollen emission season length and magnitude over the continental "
               "United States",
         authors="<b>Zhang, Y.</b> and Steiner, A.",
         venue="<i>Nature Communications</i> · 2022", link="https://doi.org/10.1038/s41467-022-28764-0",
         note="Highlighted by Nature"),
]
