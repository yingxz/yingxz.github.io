"""Research projects shown as boxes on research.html.

Each project is one dict. To add a project, copy one block and edit it, then run
python3 build.py. Fields:
  title, image (in images/web/), alt, caption (figure caption, shown on hover/zoom),
  themes: any of "modeling", "clouds", "climate", "obs" (drive the filter buttons),
  text: the description,
  status: short line (journal + year, award, talk...),
  pubs: list of (citation HTML, link or None).
"""

THEMES = {
    "modeling": "Bioaerosol modeling",
    "clouds": "Clouds & precipitation",
    "climate": "Climate change impacts",
    "obs": "Observations & ML",
}

PROJECTS = [
    dict(
        title="Global and regional pollen modeling",
        image="Picture1-1.webp", w=642, h=380,
        alt="Map of simulated global deciduous broadleaf forest pollen emission potential",
        caption="Simulated global Deciduous Broadleaf Forest pollen emission potential using CESM 3 (log grains/m2/year)",
        themes=["modeling", "climate"],
        text="Pollen is included in CESM3 simulation. Pollen emission is implemented into the land model component, "
             "namely the Community Terrestrial System Model (CTSM). Pollen emissions are then transferred to the "
             "Community Atmosphere Model (CAM) for tracer advection and deposition. Regional-to-global pollen "
             "simulations also use WRF-Chem and pollen-MPAS.",
        status="Nature Communications, 2022 (highlighted by Nature; covered by 50+ news outlets) · Science Advances (accepted)",
        pubs=[
            ("<b>Zhang, Y.</b> &amp; Steiner, A. (2022) Projected climate-driven changes in pollen emission season "
             "length and magnitude over the continental United States. <em>Nature Communications</em>.",
             "https://doi.org/10.1038/s41467-022-28764-0"),
            ("Zhang, H., Maki, T., Song, C., Crawford, I., Makra, L., <b>Zhang, Y.*</b> (co-corresponding), Leung, D., "
             "et al. (accepted) Cross-boundary transport of respirable pollen fragments sustains an overlooked "
             "component of atmospheric pollen. <em>Science Advances</em>.", None),
        ],
    ),
    dict(
        title="Climate change impacts on pollen concentration over the globe",
        image="fig1.webp", w=1600, h=646,
        alt="Map of global observed long-term average annual total pollen concentration",
        caption="Global observed long-term average annual total pollen concentration",
        themes=["climate", "obs"],
        text="With the invitation from the editor team, I am leading a global Nature Reviews Earth &amp; Environment "
             "paper synthesizing long-term pollen records across continents, in collaboration with leading "
             "international experts. This work integrates observational and modeling evidence to provide the first "
             "global perspective on climate–pollen interactions, allergenicity, and public health outcomes.",
        status="Nature Reviews Earth &amp; Environment (accepted; invited by the Chief Editor)",
        pubs=[
            ("<b>Zhang, Y.</b>, Zhang, H., Makra, L., Steiner, A., Levetin, E., Beggs, P.J., et al. (accepted) "
             "Airborne Pollen Responses to Global Environmental Change. <em>Nature Reviews Earth &amp; Environment</em>.", None),
        ],
    ),
    dict(
        title="Geoengineering impacts on ecosystems",
        image="GEO.webp", w=1438, h=868,
        alt="Comparison of future pollen emission change under SSP245 and geoengineering",
        caption="Comparison of future pollen emission change with SSP245 and Geoengineering",
        themes=["climate", "modeling"],
        text="As anthropogenic climate change intensifies, there is growing interest in climate intervention "
             "strategies designed to limit global temperature rise, such as solar radiation modification (SRM). "
             "While most SRM research has focused on physical climate responses, much less is known about "
             "ecological consequences, particularly how SRM might alter pollen emissions and related health outcomes.",
        status="Manuscript in preparation · Invited oral, 2026 Climate Engineering Gordon Research Conference",
        pubs=[],
    ),
    dict(
        title="Pollen effects on cloud microphysics and precipitation",
        image="INP.webp", w=1106, h=375,
        alt="Simulated cloud ice content with pollen and sub-pollen particles",
        caption="Pollen and sub-pollen particles increase the cloud ice content",
        themes=["clouds", "modeling"],
        text="The emitted pollen grains can rupture under high humidity to form smaller sub-pollen particles (SPPs). "
             "Both pollen and SPPs can serve as cloud condensation nuclei (CCN) and ice nucleating particles (INPs). "
             "We integrated pollen emission and rupture processes into WRF-Chem simulations and updated the Morrison "
             "microphysics scheme using aerosol-aware INP parameterizations, based on laboratory experiments "
             "(Matthews et al., 2023), to investigate the impacts of pollen and SPP on hydrometeors and "
             "precipitation in a convective system.",
        status="JGR: Atmospheres, 2024 · Journal of Advances in Modeling Earth Systems, 2023",
        pubs=[
            ("<b>Zhang, Y.</b>, Subba, T., Matthews, B., Pettersen, C., Brooks, S., and Steiner, A. (2024). Effects "
             "of pollen on hydrometeors and precipitation in a convective system. <em>JGR: Atmospheres</em>.",
             "https://doi.org/10.1029/2023JD039891"),
            ("Subba, T., <b>Zhang, Y.</b>, and Steiner, A. (2023). Simulating the Transport and Rupture of Pollen in "
             "the Atmosphere. <em>JAMES</em>.", "https://doi.org/10.1029/2022MS003329"),
        ],
    ),
    dict(
        title="Linking marine biology and cloud formation in high-latitude oceans",
        image="Alaska.webp", w=1600, h=900,
        alt="NSF NCAR and HX cruise field campaign in the Alaskan subarctic",
        caption="NSF NCAR &amp; HX cruise field campaign in Alaskan subarctic",
        themes=["clouds", "obs"],
        text="Plankton are foundational to marine ecosystems, responsible for nearly half of global oxygen "
             "production, and can act as important sources of ice-nucleating particles (INPs) in Arctic mixed-phase "
             "clouds. We collected ocean and air samples during three cruises in the Alaskan subarctic to directly "
             "link seasonal biological activity to cloud properties, improving representation of biosphere–climate "
             "interactions in the rapidly changing Arctic.",
        status="Proposal awarded: DOE EMSL Exploratory Grant",
        pubs=[],
    ),
    dict(
        title="Surface and internal heterogeneity of airborne fungal spores",
        image="Picture3.webp", w=1600, h=1140,
        alt="Chemical images of two types of fungal spores",
        caption="Pink and blue circles show two different types of fungal spores observed",
        themes=["clouds", "obs"],
        text="We used time-of-flight secondary ion mass spectrometry (ToF-SIMS) with argon cluster ion sputtering to "
             "reveal two distinct types of fungal spores. About half showed less sodium at the surface but "
             "significant liquid fatty acid signals in the cytoplasm, and might be an important but overlooked "
             "source of fatty acid aerosols. The rest have a high sodium concentration at the surface and a viscous "
             "cytoplasm.",
        status="Science Advances (accepted; co-first author)",
        pubs=[
            ("Cheng, Z.*, <b>Zhang, Y.*</b> (co-first author), et al. (accepted) Airborne Fungal Spores with Contrasting "
             "Surface Sodium and Fatty Acid Cytoplasm Alter Cloud Properties. <em>Science Advances</em>.", None),
        ],
    ),
    dict(
        title="Estimating pollen concentration with remote sensing and machine learning",
        image="Figure2.webp", w=1232, h=1152,
        alt="Machine learning framework for estimating pollen concentration",
        caption="Machine learning framework integrating satellite observations and reanalysis data to estimate "
                "atmospheric pollen concentrations (grains m-3) over the Continental United States (CONUS)",
        themes=["obs", "modeling"],
        text="Our understanding of the distribution of pollen in the atmosphere is limited by sparse observational "
             "data. To address this gap, we use satellite or ground-based aerosol optical properties to estimate "
             "pollen concentration. In one project, we combined CALIPSO observations with a machine learning "
             "framework to estimate atmospheric pollen concentration and composition across the continental "
             "United States.",
        status="Remote Sensing of Environment, 2026",
        pubs=[
            ("<b>Zhang, Y.</b>, Liu, Y., Zhu, K., Yu, H., Tan, Q., and Steiner, A. (2026) Advancing airborne pollen "
             "mapping with integrated ground and satellite observations. <em>Remote Sensing of Environment</em>, 335, "
             "115291.", "https://doi.org/10.1016/j.rse.2026.115291"),
        ],
    ),
    dict(
        title="Machine learning for biological aerosol classification",
        image="ML_PNNL.webp", w=1600, h=901,
        alt="Machine learning model framework for PBAP classification",
        caption="Machine learning model framework",
        themes=["obs"],
        text="Successful characterization of primary biological aerosol particles (PBAPs) is key to understanding "
             "their roles in the ecosystem and to simulating them in climate models. We built a machine learning "
             "model using sPLS-DA and non-negative matrix factorization (NNMF), trained on laboratory-measured pure "
             "PBAP spectra and abundance data, to identify PBAP types in aerosol mixtures as well as their abundance.",
        status="Real-time bioaerosol sensing measurements",
        pubs=[],
    ),
]
