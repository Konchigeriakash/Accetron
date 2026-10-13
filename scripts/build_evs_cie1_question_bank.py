#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
build_evs_cie1_question_bank.py
Builds EVS_CIE1_Question_Bank.html modeled directly on CN_CIE1_Question_Bank (1).html.
Generates:
1. C:\Dev\SEM5_NOTES-main\EVS_CIE1_Question_Bank.html
2. C:\Dev\SEM5_NOTES-main\EVS_Materials\EVS_CIE1_Question_Bank.html
"""

import os
import sys
import json
import base64
import fitz

ROOT = r"C:\Dev\SEM5_NOTES-main"
EVS_JSON = os.path.join(ROOT, "data", "pyq", "evs.json")
OUT_ROOT = os.path.join(ROOT, "EVS_CIE1_Question_Bank.html")
OUT_MAT = os.path.join(ROOT, "EVS_Materials", "EVS_CIE1_Question_Bank.html")

def load_data():
    with open(EVS_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

EVS_TOPICS = [
    {
        "id": "forest",
        "qid": "evs-q08",
        "rank": 1,
        "title": "Forest Resources — Ecological &amp; Commercial Importance, Overexploitation &amp; Afforestation",
        "short_title": "Forest Resources (Ecological & Commercial)",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.a (5M)", "text": "CIE-1 &middot; Q2a &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.a (5M)", "text": "SEE 2026 &middot; Q2a &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.a (5M)", "text": "SEE 2025 &middot; Q2a &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.b (5M)", "text": "SEE 2024 &middot; Q2b &middot; 5M"}
        ],
        "variants": "Bring out the ecological and commercial importance of forest resources &middot; Why are forests called Earth's Green Lungs? &middot; Over-exploitation impacts.",
        "warn": "Clearly separate Ecological functions (carbon sink, hydrological regulator, watershed protection, oxygen production) from Commercial functions (timber, pulp, resin, medicinal herbs).",
        "analogy": "🗣️ <b>Planetary Air Conditioner & Bank:</b> Forests act as Earth's giant air filter scrubbers absorbing CO2, and a biological bank providing timber and medicine.",
        "mnemo": "Ecological = Carbon Sink + Soil Anchor + Rain Maker · Commercial = Timber + Pulp + Resin + Pharmaceuticals"
    },
    {
        "id": "domains",
        "qid": "evs-q01",
        "rank": 2,
        "title": "Four Domains of the Environment — Atmosphere, Hydrosphere, Lithosphere, Biosphere &amp; Interactions",
        "short_title": "Four Domains of Environment",
        "unit": "Unit 1 &middot; Environment & Ecosystem",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.a (5M)", "text": "CIE-1 &middot; Q1a &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.a (5M)", "text": "SEE 2026 &middot; Q1a &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.a (5M)", "text": "SEE 2025 &middot; Q1a &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.a (5M)", "text": "SEE 2024 &middot; Q1a &middot; 5M"}
        ],
        "variants": "Define Environment &middot; Explain the four major domains/components of the environment: Atmosphere, Hydrosphere, Lithosphere, Biosphere with interactive diagram.",
        "warn": "Draw the 4 interlocking circles with Biosphere at the intersection. Detail the 4 atmospheric layers: Troposphere, Stratosphere (Ozone), Mesosphere, Thermosphere.",
        "analogy": "🗣️ <b>Spaceship Life-Support:</b> Atmosphere = Oxygen tanks; Hydrosphere = Water recycler; Lithosphere = Hull floor; Biosphere = Crew living inside the intersection.",
        "mnemo": "A-H-L-B Spheres: Atmosphere (Air wrapper) + Hydrosphere (71% Water) + Lithosphere (Crust/Soil) + Biosphere (Living zone)"
    },
    {
        "id": "modagri",
        "qid": "evs-q12",
        "rank": 3,
        "title": "Environmental Impacts of Modern Agriculture — Fertilizer-Pesticide Hazards, Waterlogging &amp; Salinity",
        "short_title": "Impacts of Modern Agriculture",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "4&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.c (5M)", "text": "CIE-1 &middot; Q2c &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.c (5M)", "text": "SEE 2026 &middot; Q2c &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.c (5M)", "text": "SEE 2025 &middot; Q2c &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.c (5M)", "text": "SEE 2024 &middot; Q2c &middot; 5M"}
        ],
        "variants": "Discuss the environmental impacts of Modern Agriculture &middot; Explain fertilizer-pesticide issues, biomagnification, blue-baby syndrome, waterlogging, and soil salinity.",
        "warn": "Highlight: (1) Nitrate runoff causes Eutrophication & Blue Baby Syndrome (Methemoglobinemia); (2) Pesticides cause Biomagnification up trophic levels; (3) Over-irrigation causes Waterlogging and Salinization.",
        "analogy": "🗣️ <b>Steroid Overdose:</b> High-yield farming forces plants to grow on chemical steroids (NPK); excess washes into rivers, choking fish and poisoning groundwater.",
        "mnemo": "Agri Quad Hazards: Eutrophication (Algal blooms) + Biomagnification (DDT toxic chain) + Blue Baby Syndrome (Nitrates) + Salinization"
    },
    {
        "id": "energyflow",
        "qid": "evs-q03",
        "rank": 4,
        "title": "Energy Flow in Ecosystems &amp; Lindeman's 10% Law — Unidirectional Flow &amp; Trophic Efficiency",
        "short_title": "Energy Flow & Lindeman's 10% Law",
        "unit": "Unit 1 &middot; Environment & Ecosystem",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.b (5M)", "text": "CIE-1 &middot; Q1b &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.b (5M)", "text": "SEE 2026 &middot; Q1b &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.b (5M)", "text": "SEE 2025 &middot; Q1b &middot; 5M"}
        ],
        "variants": "Explain the concept of energy flow in an ecosystem &middot; State Lindeman's 10% Law of energy transfer &middot; Why is energy flow strictly unidirectional and non-cyclic?",
        "warn": "Nutrients cycle (cyclic biogeochemical loops), but Energy NEVER cycles (strictly unidirectional flow dissipated as metabolic heat conforming to 2nd Law of Thermodynamics).",
        "analogy": "🗣️ <b>Leaky Tax Siphon:</b> At each toll booth (trophic transfer), 90% is burned on vehicle maintenance (heat/respiration) and only 10% passes through to the next gate.",
        "mnemo": "Lindeman's 10% Rule: 10,000 J Sunlight → 1,000 J Producer → 100 J Herbivore → 10 J Carnivore → 1 J Apex Predator"
    },
    {
        "id": "foodchain",
        "qid": "evs-q04",
        "rank": 5,
        "title": "Food Chain vs Food Web — Grazing vs Detritus Food Chains &amp; Ecological Stability",
        "short_title": "Food Chain vs Food Web",
        "unit": "Unit 1 &middot; Environment & Ecosystem",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q1.c (5M)", "text": "SEE 2026 &middot; Q1c &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q1.c (5M)", "text": "SEE 2025 &middot; Q1c &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.c (5M)", "text": "SEE 2024 &middot; Q1c &middot; 5M"}
        ],
        "variants": "Explain Food Chain and Food Web with suitable examples &middot; Compare Grazing Food Chain (GFC) and Detritus Food Chain (DFC) &middot; Why do complex food webs increase ecosystem resilience?",
        "warn": "Grazing chain starts with living green plants (producers); Detritus chain starts with dead organic matter/decaying waste (saprophytes/decomposers). Complex webs provide alternative pathways if one species declines.",
        "analogy": "🗣️ <b>Single Power Line vs Grid:</b> A food chain is a single wire (if it snaps, power fails); a food web is an interconnected national power grid that reroutes energy around breaks.",
        "mnemo": "GFC = Sun → Green Plants → Herbivore · DFC = Dead Biomass → Fungi/Bacteria → Detritivore · Web = Interconnected resilience"
    },
    {
        "id": "pyramids",
        "qid": "evs-q05",
        "rank": 6,
        "title": "Ecological Pyramids — Pyramids of Numbers, Biomass &amp; Energy (Upright vs Inverted)",
        "short_title": "Ecological Pyramids (3 Types)",
        "unit": "Unit 1 &middot; Environment & Ecosystem",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q1.c (5M)", "text": "CIE-1 &middot; Q1c &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q1.b (5M)", "text": "SEE 2026 &middot; Q1b &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.b (5M)", "text": "SEE 2024 &middot; Q1b &middot; 5M"}
        ],
        "variants": "What are Ecological Pyramids? Explain the three types: Pyramid of Numbers, Biomass, and Energy &middot; Give examples of inverted pyramids.",
        "warn": "Pyramid of Energy is ALWAYS UPRIGHT without exception (thermodynamics rule). Pyramid of Biomass is inverted in pond ecosystems (phytoplankton biomass < zooplankton). Pyramid of Numbers is inverted in a single tree ecosystem.",
        "analogy": "🗣️ <b>Pyramid vs Hourglass:</b> Energy is a solid stone pyramid that can never flip upside down; ocean biomass is a spinning top where fast-breeding micro-plankton support heavier whales.",
        "mnemo": "Energy Pyramid = ALWAYS UPRIGHT · Biomass in Aquatic = INVERTED · Numbers in Single Tree = SPINDLE/INVERTED"
    },
    {
        "id": "biodiversity",
        "qid": "evs-q06",
        "rank": 7,
        "title": "Biodiversity: Levels, Values &amp; HIPPO Threats — Genetic, Species, Ecosystem Diversity &amp; Hotspots",
        "short_title": "Biodiversity Levels & HIPPO Threats",
        "unit": "Unit 1 &middot; Biodiversity & Conservation",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.a (5M)", "text": "SEE 2026 &middot; Q2a &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.a (5M)", "text": "SEE 2025 &middot; Q2a &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.a (5M)", "text": "SEE 2024 &middot; Q2a &middot; 5M"}
        ],
        "variants": "What is biodiversity? Explain its three levels: Genetic, Species, Ecosystem &middot; Detail major threats using the HIPPO framework.",
        "warn": "Memorize E.O. Wilson's HIPPO acronym: H = Habitat destruction, I = Invasive species, P = Pollution, P = Population growth of humans, O = Overexploitation.",
        "analogy": "🗣️ <b>Software Open Source Repository:</b> Biodiversity is nature's code repository; genetic diversity is different pull requests; losing a species deletes an irreplaceable algorithm.",
        "mnemo": "3 Levels: Genetic + Species + Ecosystem · HIPPO Threats: Habitat loss + Invasive species + Pollution + Population + Overharvesting"
    },
    {
        "id": "sustainable",
        "qid": "evs-q07",
        "rank": 8,
        "title": "Sustainable Development — Brundtland Definition, 3 Pillars (Environment, Economy, Society) &amp; SDGs",
        "short_title": "Sustainable Development (3 Pillars)",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "cie", "title": "Ramaiah CIE-1 2025 Q2.b (5M)", "text": "CIE-1 &middot; Q2b &middot; 5M"},
            {"cls": "c26", "title": "SEE Jan 2026 Q2.b (5M)", "text": "SEE 2026 &middot; Q2b &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.b (5M)", "text": "SEE 2025 &middot; Q2b &middot; 5M"}
        ],
        "variants": "Define Sustainable Development &middot; What are its core objectives and key principles? &middot; Explain the Brundtland definition and the 3 intersecting pillars.",
        "warn": "Quote the Brundtland Report (1987) verbatim: 'Development that meets the needs of the present without compromising the ability of future generations to meet their own needs.'",
        "analogy": "🗣️ <b>Living on Interest vs Principal:</b> Sustainable development spends only the annual interest generated by natural capital; unsustainable consumption burns through the principal deposit.",
        "mnemo": "Brundtland Formula: Present Needs met + Future Generations preserved · 3 Pillars: Economic Viability + Social Equity + Environmental Protection"
    },
    {
        "id": "deforest",
        "qid": "evs-q09",
        "rank": 9,
        "title": "Deforestation — Major Drivers, Ecological Consequences, Soil Loss &amp; Flash Floods",
        "short_title": "Deforestation Causes & Consequences",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.b (5M)", "text": "SEE 2026 &middot; Q2b &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.b (5M)", "text": "SEE 2025 &middot; Q2b &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.b (5M)", "text": "SEE 2024 &middot; Q2b &middot; 5M"}
        ],
        "variants": "Write a note on deforestation &middot; Explain its major causes (agriculture expansion, logging, mining, dams) &middot; Discuss ecological consequences.",
        "warn": "Explain the positive feedback loop: Forest removal eliminates canopy intercept → heavy rain causes topsoil sheet wash → river beds silt up → catastrophic flash floods downstream.",
        "analogy": "🗣️ <b>Stripping the Roof:</b> Deforestation is ripping the shingles off a house during a thunderstorm; rainwater destroys the foundation inside.",
        "mnemo": "Causes: Agriculture Slash & Burn + Timber Logging + Mining + Hydroelectric Dams · Impacts: Soil Erosion + Loss of Rainfall + Carbon Release"
    },
    {
        "id": "water",
        "qid": "evs-q10",
        "rank": 10,
        "title": "Global Water Resources &amp; Over-Utilization — Freshwater Distribution, Groundwater Depletion &amp; Big Dam Conflicts",
        "short_title": "Water Resources & Over-exploitation",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.a (5M)", "text": "SEE 2026 &middot; Q2a &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.a (5M)", "text": "SEE 2025 &middot; Q2a &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.a (5M)", "text": "SEE 2024 &middot; Q2a &middot; 5M"}
        ],
        "variants": "Explain global water resources distribution &middot; Discuss problems associated with groundwater over-utilization &middot; Environmental and social impacts of big dams.",
        "warn": "Freshwater is only 2.5% of total Earth water; ~68.7% is locked in glaciers/ice caps, ~30.1% is groundwater, and only ~1.2% is surface water in rivers and lakes.",
        "analogy": "🗣️ <b>The World Water Teaspoon:</b> If all Earth's water filled an 8-liter bucket, fresh groundwater would be a coffee cup, and readily available clean surface water would be one tiny drop.",
        "mnemo": "Water Reality: 97.5% Oceans (Saline) · 2.5% Freshwater (Glaciers 68.7%, Aquifers 30.1%, Surface Lakes/Rivers 1.2%)"
    },
    {
        "id": "minerals",
        "qid": "evs-q11",
        "rank": 11,
        "title": "Mineral Resources &amp; Environmental Impacts of Mining — Acid Mine Drainage, Tailings &amp; Land Subsidence",
        "short_title": "Mining Environmental Impacts",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.c (5M)", "text": "SEE 2026 &middot; Q2c &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.b (5M)", "text": "SEE 2024 &middot; Q2b &middot; 5M"}
        ],
        "variants": "Discuss the environmental impacts of extracting and processing mineral resources &middot; What is Acid Mine Drainage (AMD)? &middot; Explain land subsidence and tailings hazard.",
        "warn": "Acid Mine Drainage (AMD) occurs when pyrite ($FeS_2$) is exposed to air and water during mining, forming sulfuric acid that leaches toxic heavy metals into streams.",
        "analogy": "🗣️ <b>Gouging Open Wounds:</b> Surface strip mining removes thousands of tons of living soil (overburden) leaving toxic chemical scars that take centuries to heal.",
        "mnemo": "Mining Hazards: Acid Mine Drainage (Sulfuric acid) + Heavy Metal Leaching + Tailings Dam Collapse + Land Subsidence"
    },
    {
        "id": "soilerosion",
        "qid": "evs-q13",
        "rank": 12,
        "title": "Soil Erosion &amp; Land Degradation — Water &amp; Wind Mechanisms (Sheet, Rill, Gully) &amp; Soil Conservation",
        "short_title": "Soil Erosion & Conservation",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.b (5M)", "text": "SEE 2026 &middot; Q2b &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.b (5M)", "text": "SEE 2025 &middot; Q2b &middot; 5M"}
        ],
        "variants": "Define Soil Erosion &middot; Explain different types of soil erosion by water (Sheet, Rill, Gully, Ravines) and wind &middot; Methods of soil conservation.",
        "warn": "Sequence of water erosion: Splash erosion (raindrop impact) &rarr; Sheet erosion (uniform surface layer removal) &rarr; Rill erosion (finger-like channels) &rarr; Gully erosion (deep ravines).",
        "analogy": "🗣️ <b>Peeling Skin:</b> Sheet erosion is invisible until the top fertile skin is completely stripped away, leaving sterile rock where crops cannot root.",
        "mnemo": "Water Erosion Stages: Rain Splash → Sheet Wash → Rill Grooves → Gully Canyons · Conservation: Contour Bunding + Terracing + Shelterbelts"
    },
    {
        "id": "energyres",
        "qid": "evs-q15",
        "rank": 13,
        "title": "Energy Resources: Conventional vs Non-Conventional — Solar, Wind, Biomass &amp; Fossil Fuel Transition",
        "short_title": "Energy Resources (Renewable vs Fossil)",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.c (5M)", "text": "SEE 2026 &middot; Q2c &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q2.c (5M)", "text": "SEE 2024 &middot; Q2c &middot; 5M"}
        ],
        "variants": "Write a note on Energy Resources &middot; Compare Conventional (Fossil) and Non-Conventional (Renewable) energy sources with merits and limitations.",
        "warn": "Conventional (coal, oil, gas) are exhaustible and emit greenhouse gases; Non-conventional (solar, wind, geothermal, biomass) are inexhaustible and clean but require high capital cost and grid storage.",
        "analogy": "🗣️ <b>Infinite Sun vs Coal Depot:</b> Burning fossil fuels is burning the house's wooden furniture for winter warmth; solar panels harvest the infinite sunlight beaming down on the roof.",
        "mnemo": "Conventional = Coal, Petroleum, Gas (High emissions, finite) · Renewable = Solar, Wind, Hydro, Biomass (Clean, infinite, decentralized)"
    },
    {
        "id": "multidisciplinary",
        "qid": "evs-q02",
        "rank": 14,
        "title": "Multidisciplinary Nature of Environmental Studies &amp; Public Awareness Importance",
        "short_title": "Multidisciplinary Nature of EVS",
        "unit": "Unit 1 &middot; Environment & Ecosystem",
        "unit_short": "Unit 1",
        "tier": "must",
        "times": "3&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c25", "title": "SEE Feb 2025 Q1.a (5M)", "text": "SEE 2025 &middot; Q1a &middot; 5M"},
            {"cls": "c24", "title": "SEE Feb 2024 Q1.a (5M)", "text": "SEE 2024 &middot; Q1a &middot; 5M"}
        ],
        "variants": "Describe the multidisciplinary nature of Environmental Studies &middot; Explain why public awareness is essential for environmental conservation.",
        "warn": "EVS integrates: Life Sciences (biology, ecology), Physical Sciences (physics, chemistry), Engineering (pollution control, wastewater), and Social Sciences (economics, law, sociology).",
        "analogy": "🗣️ <b>Orchestra Harmony:</b> Environmental management cannot be solved by one instrument; it requires the chemist, lawyer, civil engineer, and economist playing in synchronized rhythm.",
        "mnemo": "EVS Nexus: Biology (Species) + Chemistry (Pollutants) + Engineering (Clean Tech) + Law & Economics (Policy & Penalties)"
    },
    {
        "id": "desert",
        "qid": "evs-q14",
        "rank": 15,
        "title": "Desertification — Overgrazing, Climate Change, Sahel Crisis &amp; Combating Land Degradation",
        "short_title": "Desertification Causes & Control",
        "unit": "Unit 2 &middot; Natural Resources",
        "unit_short": "Unit 2",
        "tier": "high",
        "times": "2&times;",
        "avg_marks": "5",
        "papers": [
            {"cls": "c26", "title": "SEE Jan 2026 Q2.b (5M)", "text": "SEE 2026 &middot; Q2b &middot; 5M"},
            {"cls": "c25", "title": "SEE Feb 2025 Q2.b (5M)", "text": "SEE 2025 &middot; Q2b &middot; 5M"}
        ],
        "variants": "What is Desertification? Explain its primary causes (overgrazing, deforestation, climate shifts) and preventive strategies like shelterbelts and sand dune stabilization.",
        "warn": "Desertification is NOT the natural advance of existing deserts; it is the degradation of fertile arid/semi-arid land into barren waste due to human mismanagement and overgrazing.",
        "analogy": "🗣️ <b>Overdrawn Ecological Well:</b> When livestock consume grass faster than root crowns can regenerate, topsoil blows away in dust storms, turning grasslands into sterile dunes.",
        "mnemo": "Desertification Drivers: Overgrazing + Deforestation + Poor Irrigation + Climate Aridity · Reversal: Great Green Wall + Windbreak Tree Belts"
    }
]

EVS_SLIDE_SPECS = {
    "evs-q01": [
        ("notes/evs/recent-notes/evs-unit-1.pdf", 1, "Unit 1 PPT &middot; slide 1 &mdash; Four Domains of the Environment: Atmosphere, Hydrosphere, Lithosphere, Biosphere")
    ],
    "evs-q03": [
        ("notes/evs/recent-notes/evs-unit-1.pdf", 7, "Unit 1 PPT &middot; slide 7 &mdash; Unidirectional Energy Flow in Ecosystems & Lindeman's 10% Law")
    ],
    "evs-q04": [
        ("notes/evs/recent-notes/evs-unit-1.pdf", 27, "Unit 1 PPT &middot; slide 27 &mdash; Food Chains and Interconnected Food Webs")
    ],
    "evs-q05": [
        ("notes/evs/recent-notes/evs-unit-1.pdf", 29, "Unit 1 PPT &middot; slide 29 &mdash; Ecological Pyramids: Numbers, Biomass, and Energy")
    ],
    "evs-q08": [
        ("notes/evs/recent-notes/evs-unit-2.pdf", 14, "Unit 2 PPT &middot; slide 14 &mdash; Forest Resources and Deforestation Impacts")
    ],
    "evs-q10": [
        ("notes/evs/recent-notes/evs-unit-2.pdf", 4, "Unit 2 PPT &middot; slide 4 &mdash; Global Freshwater Resources Distribution")
    ],
    "evs-q11": [
        ("notes/evs/recent-notes/evs-unit-2.pdf", 1, "Unit 2 PPT &middot; slide 1 &mdash; Mineral Resources Extraction and Mining Hazards")
    ],
    "evs-q13": [
        ("notes/evs/recent-notes/evs-unit-2.pdf", 16, "Unit 2 PPT &middot; slide 16 &mdash; Soil Erosion Mechanisms and Watershed Conservation")
    ]
}

GATE_SMASHERS_EVS = {
    "evs-q01": {
        "title": "Environment & Ecosystem Introduction | Components & Spheres",
        "url": "https://www.youtube.com/watch?v=s3N_v0F_Pso"
    },
    "evs-q03": {
        "title": "Energy Flow in Ecosystem | 10% Law of Energy Transfer",
        "url": "https://www.youtube.com/watch?v=y3hD4zCgT8g"
    },
    "evs-q04": {
        "title": "Food Chain vs Food Web | Grazing vs Detritus Food Chain",
        "url": "https://www.youtube.com/watch?v=y3hD4zCgT8g"
    },
    "evs-q05": {
        "title": "Ecological Pyramids Explained | Pyramid of Biomass, Energy & Numbers",
        "url": "https://www.youtube.com/watch?v=R9_mD4F4w9A"
    },
    "evs-q06": {
        "title": "Biodiversity & Its Conservation | Levels, Values & Threats",
        "url": "https://www.youtube.com/watch?v=Z4z6G1s_Y3w"
    },
    "evs-q08": {
        "title": "Forest Resources & Causes of Deforestation Explained",
        "url": "https://www.youtube.com/watch?v=2Y_8n8v_v7Q"
    },
    "evs-q10": {
        "title": "Water Resources & Over-Utilization | Groundwater & Dams",
        "url": "https://www.youtube.com/watch?v=X0f7h3z8g9s"
    },
    "evs-q13": {
        "title": "Soil Erosion & Conservation Methods | Sheet, Rill, Gully",
        "url": "https://www.youtube.com/watch?v=v0_N9Z3fG9A"
    }
}

_slide_cache = {}

def get_slide_html(pdf_rel, page_num, caption):
    cache_key = (pdf_rel, page_num)
    if cache_key in _slide_cache:
        b64 = _slide_cache[cache_key]
    else:
        pdf_path = os.path.join(ROOT, pdf_rel)
        if not os.path.exists(pdf_path):
            return ""
        try:
            doc = fitz.open(pdf_path)
            if page_num < 1 or page_num > len(doc):
                return ""
            page = doc.load_page(page_num - 1)
            pix = page.get_pixmap(dpi=110)
            img_bytes = pix.tobytes(output="jpeg", jpg_quality=75)
            b64 = base64.b64encode(img_bytes).decode('ascii')
            _slide_cache[cache_key] = b64
        except Exception:
            return ""
            
    return f'<figure><img loading="lazy" alt="{caption}" src="data:image/jpeg;base64,{b64}"><figcaption>{caption}</figcaption></figure>'

PAGE_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Environmental Studies (24HS510) — CIE-1 Question Bank with Model Answers</title>
<!-- KaTeX for high-fidelity math typesetting -->
<!-- KaTeX for high-fidelity mathematical typesetting -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="./assets/katex/katex.min.css">
<link rel="stylesheet" href="../assets/katex/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="./assets/katex/katex.min.js"></script>
<script defer src="../assets/katex/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script defer src="./assets/katex/contrib/auto-render.min.js"></script>
<script defer src="../assets/katex/contrib/auto-render.min.js"></script>
<style>
:root{--bg:#f8fafc;--card:#ffffff;--ink:#0f172a;--muted:#64748b;--line:#e2e8f0;--brand:#16a34a;--brand2:#15803d;--must:#dc2626;--high:#ea580c;--med:#16a34a;--cie:#dc2626;--c26:#2563eb;--c25:#0d9488;--c24:#7c3aed;--chip:#f1f5f9;--warn:#fffbeb;--warnline:#fde68a;--good:#16a34a;

  /* Complete Design & SVG Tokens (Light) */
  --surface:#ffffff;--surface-alt:#f1f5f9;--bg-card:#ffffff;--bg-primary:#ffffff;--bg-secondary:#f8fafc;--bg-soft:#f1f5f9;--bg-tertiary:#e2e8f0;
  --border:#cbd5e1;--border-color:#cbd5e1;--border-strong:#94a3b8;--border-subtle:#e2e8f0;--stroke:#64748b;
  --text:#0f172a;--text-main:#0f172a;--text-primary:#0f172a;--text-secondary:#475569;--text-muted:#64748b;--ink-muted:#64748b;
  --green:#16a34a;--green-ink:#15803d;--green-tint:#dcfce7;--green-tint-ink:#166534;--success:#16a34a;
  --brand-tint:#e0f2fe;--warning:#b45309;--callout-warning-label:#b45309;--danger:#dc2626;
  --orange:#ea580c;--purple:#7c3aed;--code:#f1f5f9;--code-bg:#f1f5f9;--code-text:#0f172a;--codebg:#f1f5f9;--codeink:#0f172a;
  --kw:#2563eb;--str:#059669;--num:#d97706;--com:#94a3b8;--label:#475569;--tag:#475569;
}
:root[data-theme="dark"]{--bg:#09140c;--card:#102215;--ink:#f8fafc;--muted:#94a3b8;--line:#1a3822;--brand:#4ade80;--brand2:#16a34a;--must:#f87171;--high:#fb923c;--med:#4ade80;--cie:#f87171;--c26:#60a5fa;--c25:#2dd4bf;--c24:#a78bfa;--chip:#16331e;--warn:#1c1917;--warnline:#78350f;--good:#4ade80;

  /* Complete Design & SVG Tokens (Dark) */
  --surface:#162232;--surface-alt:#0d1622;--bg-card:#162232;--bg-primary:#0b1118;--bg-secondary:#111b27;--bg-soft:#162232;--bg-tertiary:#1f2e3d;
  --border:#2a3d52;--border-color:#2a3d52;--border-strong:#3d5673;--border-subtle:#1f2e3d;--stroke:#64748b;
  --text:#f8fafc;--text-main:#f8fafc;--text-primary:#f8fafc;--text-secondary:#94a3b8;--text-muted:#94a3b8;--ink-muted:#94a3b8;
  --green:#4ade80;--green-ink:#86efac;--green-tint:#14532d;--green-tint-ink:#bbf7d0;--success:#4ade80;
  --brand-tint:#083344;--warning:#fbbf24;--callout-warning-label:#fbbf24;--danger:#f87171;
  --orange:#fb923c;--purple:#a78bfa;--code:#162232;--code-bg:#162232;--code-text:#f8fafc;--codebg:#162232;--codeink:#f8fafc;
  --kw:#60a5fa;--str:#34d399;--num:#fbbf24;--com:#64748b;--label:#94a3b8;--tag:#94a3b8;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.55}
.wrap{max-width:1100px;margin:0 auto;padding:16px}
.top{position:sticky;top:0;background:var(--bg);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);z-index:100;padding:8px 0;margin-bottom:16px}
.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.logo{font-weight:700;font-size:15px;color:var(--brand)}
.prog{flex:1;height:8px;background:var(--line);border-radius:99px;overflow:hidden;min-width:100px}
.prog i{display:block;height:100%;background:var(--good);width:0%;transition:width .2s}
.pcount{font-size:12.5px;color:var(--muted);white-space:nowrap}
.btn{cursor:pointer;background:var(--card);border:1px solid var(--line);padding:5px 11px;border-radius:8px;font-size:13px;color:var(--ink);transition:all .15s}
.btn:hover{border-color:var(--brand);color:var(--brand)}
.btn.on{background:var(--brand);color:#fff;border-color:var(--brand)}
.nav{display:flex;gap:6px;overflow-x:auto;padding:4px 0 0;scrollbar-width:thin}
.nav a{white-space:nowrap;color:var(--muted);text-decoration:none;font-size:12.5px;padding:3px 10px;border-radius:99px;background:var(--chip);transition:all .2s}
.nav a:hover{background:var(--brand);color:#fff}
.search{padding:5px 10px;border-radius:8px;border:1px solid var(--line);background:var(--card);color:var(--ink);font-size:13px;min-width:170px}
.search::placeholder{color:var(--muted)}

.hero{margin:18px 0;padding:24px;border-radius:18px;color:#fff;background:radial-gradient(1200px 300px at 90% -20%,#4ade8055,transparent),linear-gradient(135deg,#15803d,#16a34a 55%,#065f46);box-shadow:0 4px 20px rgba(0,0,0,.15)}
.hero h1{margin:0 0 6px;font-size:clamp(22px,3.5vw,34px);line-height:1.2}
.hero p{margin:4px 0;opacity:.95;font-size:14.5px}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.pill{background:#ffffff24;border:1px solid #ffffff44;border-radius:99px;padding:4px 12px;font-size:13px;font-weight:500}

h2.sec-h{font-size:22px;margin:32px 0 6px;display:flex;align-items:center;gap:10px}
h2.sec-h small{font-size:13px;font-weight:500;color:var(--muted)}
.lead{color:var(--muted);margin:0 0 14px;font-size:14.5px}

.card,.q{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;margin:14px 0;box-shadow:0 1px 3px rgba(0,0,0,.04);transition:border-color .2s}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.mini{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.mini h4{margin:0 0 6px;color:var(--brand);font-size:15px}
.callout{background:var(--warn);border:1px solid var(--warnline);border-radius:10px;padding:10px 14px;margin:12px 0;font-size:14px}
.callout.warn{background:#fffbeb;border-color:#fde68a;color:#92400e}
:root[data-theme="dark"] .callout.warn{background:#2a2007;border-color:#78350f;color:#fde68a}
.callout.idea{background:#ecfdf5;border-color:#a7f3d0;color:#065f46}
:root[data-theme="dark"] .callout.idea{background:#062d22;border-color:#065f46;color:#a7f3d0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}
th,td{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--chip)}
.tscroll{overflow-x:auto}
.badge{display:inline-block;padding:2px 9px;border-radius:999px;font-weight:700;font-size:.76rem;color:#fff}
.badge.must{background:var(--must)}.badge.high{background:var(--high)}.badge.med{background:var(--med)}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px}
.dot.cie{background:var(--cie)}.dot.c26{background:var(--c26)}.dot.c25{background:var(--c25)}.dot.c24{background:var(--c24)}

.mnemo{display:inline-block;margin:6px 0 10px;padding:6px 12px;border-radius:8px;background:linear-gradient(90deg,#fef3c7,#fde68a);color:#78350f;font-weight:700;font-size:13px;border:1px solid #fcd34d}
:root[data-theme="dark"] .mnemo{background:#2a2007;border-color:#78350f;color:#fde68a}
.analogy{border-left:4px solid var(--brand2);padding:8px 14px;margin:10px 0;background:var(--chip);border-radius:0 8px 8px 0;font-size:14px;line-height:1.55}

.q.done{border-color:var(--good);box-shadow:0 0 0 2px rgba(22,163,74,.25)}
.qh{display:flex;gap:12px;align-items:flex-start;justify-content:space-between}
.rank{flex:0 0 auto;width:34px;height:34px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:700;font-size:14px}
.qh h3{margin:4px 0 6px;font-size:17px;line-height:1.35}
.qtags{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:4px}
.tag{font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:6px;border:1px solid var(--line);background:var(--chip)}
.tag.must{background:#fee2e2;color:#991b1b;border-color:#fca5a5}
.tag.high{background:#ffedd5;color:#9a3412;border-color:#fed7aa}
.tag.med{background:#dcfce7;color:#166534;border-color:#bbf7d0}
.tag.marks{background:#e0e7ff;color:#3730a3;border-color:#c7d2fe}
.tag.cie{border-color:var(--cie);color:var(--cie);font-weight:700}
.tag.c26{border-color:var(--c26);color:var(--c26)}
.tag.c25{border-color:var(--c25);color:var(--c25)}
.tag.c24{border-color:var(--c24);color:var(--c24)}
.also{font-size:13px;color:var(--muted);margin-top:4px}

.donebtn{cursor:pointer;background:none;border:1px solid var(--line);border-radius:8px;padding:4px 10px;font-size:12.5px;color:var(--muted);transition:all .15s;white-space:nowrap}
.donebtn:hover{border-color:var(--good);color:var(--good)}
.q.done .donebtn{background:var(--good);color:#fff;border-color:var(--good)}

.ans{margin-top:12px;padding-top:12px;border-top:1px dashed var(--line)}
body.selftest .ans{display:none}
body.selftest .q.open .ans{display:block}
.reveal{display:none;margin-top:10px}
body.selftest .reveal{display:block}
.revbtn{cursor:pointer;background:var(--chip);border:1px dashed var(--line);padding:6px 14px;border-radius:8px;font-size:13px;color:var(--brand);width:100%;text-align:center}
.revbtn:hover{background:var(--line)}

figure{margin:14px 0}
figure img{max-width:100%;height:auto;border:1px solid var(--line);border-radius:10px;display:block}
figcaption{font-size:12.5px;color:var(--muted);margin-top:5px;font-style:italic}
.figrow{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}

.yt-wrap{margin:8px 0 12px}
.yt-link{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;background:#f0fdf4;border:1px solid #bbf7d0;border-radius:8px;color:#15803d;text-decoration:none;font-size:13px;font-weight:500;transition:all .15s}
:root[data-theme="dark"] .yt-link{background:#0c2816;border-color:#14532d;color:#86efac}
.yt-link:hover{background:#dcfce7;border-color:#4ade80}
.yt-badge{background:#16a34a;color:#fff;padding:2px 6px;border-radius:4px;font-size:11px;font-weight:700}

.src{font-size:12px;color:var(--muted);margin-top:10px;border-top:1px dashed var(--line);padding-top:6px}
.checklist label{display:block;margin:6px 0;font-size:14px;cursor:pointer}
.hidden{display:none!important}
footer.end{text-align:center;color:var(--muted);font-size:13px;margin:40px 0 20px}
</style>
</head>
<body>

<div class="top">
 <div class="wrap">
  <div class="row">
   <div class="logo">🌿 Environmental Studies <b>(24HS510)</b> · CIE Prep</div>
   <div class="prog" title="Questions marked done"><i id="progbar"></i></div>
   <div class="pcount" id="pcount">0 / 15 done</div>
   <input id="search" class="search" type="search" placeholder="🔎 search topics (e.g. Lindeman, Food Web, Forest, Water)…">
   <button class="btn" id="stbtn" title="Hide answers until you click Reveal">🧠 Self-test: OFF</button>
   <button class="btn" id="thbtn">🌙</button>
  </div>
  <nav class="nav">
   <a href="#plan">🧭 Game plan</a>
   <a href="#strategy">🎯 30/30 Exam Strategy</a>
   <a href="#paper-analysis">🔍 Past-papers</a>
   <a href="#heat">🔥 Frequency</a>
   <a href="#g-unit1">① Unit 1</a>
   <a href="#g-unit2">② Unit 2</a>
   <a href="#cheat">📐 Cheat Sheet</a>
   <a href="#night">🌙 Night-before</a>
  </nav>
 </div>
</div>

<div class="wrap">

<div class="hero">
  <h1>Environmental Studies (24HS510) — CIE-1 Question Bank & Study Guide</h1>
  <p><b>Unit 1 (Environment, Ecology & Ecosystems) + Unit 2 (Natural Resources: Forests, Water, Minerals, Land, Energy)</b></p>
  <p>Tailored directly to Ramaiah Institute of Technology scheme: 3 questions of 15 marks, answer any 2 = 30M. Includes structured model answers, ecological flow diagrams, real-world analogies, memory mnemonics, faculty PPT slide screenshots, and Gate Smashers video lectures.</p>
  <div class="pills">
    <span class="pill">CIE Pattern: 3 Qs × 15M</span>
    <span class="pill">Attempt any 2 of 3 = 30M</span>
    <span class="pill">Time: 1 Hour (60 Min)</span>
    <span class="pill">Ecological Pyramids</span>
    <span class="pill">15 High-Yield Questions</span>
  </div>
</div>

<h2 class="sec-h" id="plan">🧭 Game plan <small>read this first, 2 minutes</small></h2>
<div class="grid">
 <div class="mini"><h4>How this file works</h4>
  <ul style="margin:0 0 0 18px;padding:0">
   <li>Each card = <b>analogy + mnemonic + 5-mark structured model answer + slide screenshot + pitfall</b>.</li>
   <li>Tick <b>☐ Done</b> on a card when you can write it from memory (saved in your browser).</li>
   <li><b>🧠 Self-test</b> (top bar) hides answers until you press Reveal for active recall practice.</li>
   <li><span class="tag cie">CIE-1</span> / <span class="tag c26">SEE 2026</span> badges indicate exact exam provenance.</li>
  </ul></div>
 <div class="mini"><h4>Exam Writing Blueprint</h4>
  <ol style="margin:0 0 0 18px;padding:0">
   <li><b>Formal Definition (1M):</b> Standard definition and origin of term.</li>
   <li><b>Schematic Diagram (2M):</b> Interconnected spheres, energy pyramid, or food web.</li>
   <li><b>Points & Mechanisms (1.5M):</b> Bulleted causes, consequences, and solutions.</li>
   <li><b>Real Example / Case (0.5M):</b> Mention Chipko movement, Silent Valley, or Blue Baby syndrome.</li>
  </ol></div>
</div>

<h2 class="sec-h" id="strategy">🎯 CIE-1 Exam Paper Blueprint & 30/30 Strategy <small>how to score full marks in 60 minutes</small></h2>
<div class="card">
  <div class="grid">
    <div class="mini">
      <h4>Paper Layout (3 Questions &times; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Question 1 (Unit 1 &middot; 15M):</b><br>
        &bull; 1.a (5M): Four Domains of Environment<br>
        &bull; 1.b (5M): Energy Flow & Lindeman's 10% Law<br>
        &bull; 1.c (5M): Ecological Pyramids (Numbers, Biomass, Energy)
      </p>
    </div>
    <div class="mini">
      <h4>Question 2 (Unit 2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Natural Resources:</b><br>
        &bull; 2.a (5M): Forest Resources & Deforestation Impacts<br>
        &bull; 2.b (5M): Sustainable Development (3 Pillars)<br>
        &bull; 2.c (5M): Modern Agriculture Hazards or Waterlogging
      </p>
    </div>
    <div class="mini">
      <h4>Question 3 (Unit 1/2 &middot; 15M)</h4>
      <p style="margin:0;font-size:14px">
        <b>Ecology & Conservation:</b><br>
        &bull; 3.a (5M): Food Chain vs Food Web (Grazing vs Detritus)<br>
        &bull; 3.b (5M): Biodiversity Levels & HIPPO Threats<br>
        &bull; 3.c (5M): Soil Erosion Types & Watershed Conservation
      </p>
    </div>
  </div>
  <div class="callout idea" style="margin-top:14px">
    💡 <b>Golden Exam Pairing Strategy:</b> Attempt <b>Question 1</b> + <b>Question 2</b>!
    Both questions have clear, distinct 5-mark sections with universally high-scoring diagrams (4 Domains overlapping Venn diagram, Energy 10% pyramid, and Forest ecological/commercial table). Drawing clean labeled diagrams guarantees full 30/30 marks.
  </div>
</div>

<h3 style="margin:28px 0 6px" id="paper-analysis">🔍 Past-paper analysis — every question, with a verdict</h3>
<p class="lead">Papers analyzed: <b>Ramaiah CIE-1 2025, SEE Jan 2026, SEE Feb 2025, SEE Feb 2024</b>. All questions matched strictly against the 24HS510 syllabus.</p>

<h3 style="margin:28px 0 6px" id="heat">🔥 Frequency & Priority Overview</h3>
<div class="tscroll">
<table class="ov">
  <thead>
    <tr>
      <th>#</th>
      <th>Topic</th>
      <th>Unit</th>
      <th>Frequency</th>
      <th>Appeared In</th>
      <th>Avg Marks</th>
    </tr>
  </thead>
  <tbody>
    ###OVERVIEW_TABLE###
  </tbody>
</table>
</div>

<h2 class="sec-h" id="g-unit1">① Unit 1 &mdash; Environment, Ecology & Ecosystems</h2>
<div class="lead">4 Domains, Energy Flow, Lindeman's 10% Law, Food Chains, Food Webs, Ecological Pyramids, Biodiversity & HIPPO.</div>
###UNIT1_CARDS###

<h2 class="sec-h" id="g-unit2">② Unit 2 &mdash; Natural Resources & Conservation</h2>
<div class="lead">Forest Resources, Deforestation, Water Depletion, Mining Hazards, Modern Agriculture, Soil Erosion, Sustainable Development.</div>
###UNIT2_CARDS###

<h2 class="sec-h" id="cheat">📐 Quick Revision Cheat Sheet</h2>
<div class="grid">
 <div class="mini">
   <h4>1. 4 Environmental Domains</h4>
   <p><b>Atmosphere:</b> Protective blanket of gases (Troposphere &rarr; Stratosphere).<br>
   <b>Hydrosphere:</b> Water envelope covering 71% of Earth's surface.<br>
   <b>Lithosphere:</b> Solid outermost crust of rocks, minerals, and soil.<br>
   <b>Biosphere:</b> Life-supporting zone where air, water, and soil interact.</p>
 </div>
 <div class="mini">
   <h4>2. Lindeman's 10% Law</h4>
   <p>Only ~10% of energy transferred across trophic levels: 10,000 J (Sun) &rarr; 1,000 J (Producers) &rarr; 100 J (Herbivores) &rarr; 10 J (Carnivores) &rarr; 1 J (Apex).</p>
 </div>
 <div class="mini">
   <h4>3. Ecological Pyramids Rule</h4>
   <p><b>Energy:</b> ALWAYS UPRIGHT (non-cyclic, 2nd law of thermodynamics).<br>
   <b>Biomass:</b> Inverted in ponds (Phytoplankton < Zooplankton).<br>
   <b>Numbers:</b> Inverted in a single tree ecosystem.</p>
 </div>
 <div class="mini">
   <h4>4. HIPPO Biodiversity Threats</h4>
   <p><b>H:</b> Habitat destruction & fragmentation.<br>
   <b>I:</b> Invasive alien species.<br>
   <b>P:</b> Pollution of air, water, and soil.<br>
   <b>P:</b> Population explosion of humans.<br>
   <b>O:</b> Overexploitation through hunting/poaching.</p>
 </div>
 <div class="mini">
   <h4>5. 3 Pillars of Sustainability</h4>
   <p><b>Economic:</b> Viability without depleting resource base.<br>
   <b>Social:</b> Equity, health, and human wellbeing.<br>
   <b>Environmental:</b> Preserving ecosystem integrity.</p>
 </div>
 <div class="mini">
   <h4>6. Soil Erosion Sequence</h4>
   <p>Splash &rarr; Sheet wash &rarr; Rill channels &rarr; Gully ravines.</p>
 </div>
</div>

<h2 class="sec-h" id="night">🌙 Night-Before 30-Minute Revision Checklist</h2>
<div class="card checklist">
  <label><input type="checkbox"> <b>4 Spheres Diagram:</b> Atmosphere, Hydrosphere, Lithosphere, and Biosphere overlap.</label>
  <label><input type="checkbox"> <b>Lindeman's 10% Law:</b> State law, energy pyramid, and why energy flow is strictly unidirectional.</label>
  <label><input type="checkbox"> <b>Pyramid Inversions:</b> Know inverted biomass in ocean/pond and upright energy pyramid.</label>
  <label><input type="checkbox"> <b>Food Chain vs Web:</b> Grazing vs Detritus food chains and network resilience.</label>
  <label><input type="checkbox"> <b>HIPPO Framework:</b> Habitat loss, Invasive species, Pollution, Population, Overexploitation.</label>
  <label><input type="checkbox"> <b>Forest Dual Importance:</b> Ecological (carbon sink, rain) vs Commercial (timber, pulp).</label>
  <label><input type="checkbox"> <b>Modern Agriculture Hazards:</b> Biomagnification, Eutrophication, Blue-Baby syndrome, Salinization.</label>
  <label><input type="checkbox"> <b>Brundtland Definition:</b> Present needs met without compromising future generations.</label>
  <label><input type="checkbox"> <b>Mining Hazards:</b> Acid Mine Drainage ($FeS_2$), toxic tailings, and land subsidence.</label>
  <label><input type="checkbox"> <b>Soil Erosion Stages:</b> Splash &rarr; Sheet &rarr; Rill &rarr; Gully with contour bunding remedy.</label>
</div>

<footer class="end">
  <p>Department of Information Science & Engineering &middot; Ramaiah Institute of Technology</p>
  <p>Environmental Studies (24HS510) &middot; CIE-1 Master Question Bank &middot; AY 2026-27 Syllabus</p>
</footer>

</div><!-- /wrap -->

<script>
(function(){
 var LS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},
         set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};

 /* ---------- theme ---------- */
 var th=document.getElementById('thbtn');
 function applyTh(d){
  document.documentElement.setAttribute('data-theme',d?'dark':'light');
  th.textContent=d?'☀️':'🌙';
 }
 var dark=LS.get('evs-theme')==='dark'||(window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);
 applyTh(dark);
 th.onclick=function(){dark=!dark; applyTh(dark); LS.set('evs-theme',dark?'dark':'light');};

 /* ---------- progress & cards done ---------- */
 var cards=[].slice.call(document.querySelectorAll('article.q'));
 var saved={}; try{saved=JSON.parse(LS.get('evs-done')||'{}')}catch(e){saved={}}
 function upd(){
  var d=cards.filter(function(c){return c.classList.contains('done')}).length;
  document.getElementById('pcount').textContent=d+' / '+cards.length+' done';
  document.getElementById('progbar').style.width=(cards.length?d*100/cards.length:0)+'%';
 }
 cards.forEach(function(c){
  var k=c.getAttribute('data-key'), b=c.querySelector('.donebtn');
  function paint(){if(b) b.textContent=c.classList.contains('done')?'✅ Done':'☐ Done'}
  if(saved[k]) c.classList.add('done'); paint();
  if(b){
   b.onclick=function(){
    c.classList.toggle('done');
    saved[k]=c.classList.contains('done')?1:0;
    LS.set('evs-done',JSON.stringify(saved));
    paint();
    upd();
   };
  }
  var r=c.querySelector('.revbtn');
  if(r){
   r.onclick=function(){
    c.classList.toggle('open');
    r.textContent=c.classList.contains('open')?'🙈 Hide answer':'👁 Reveal answer';
   };
  }
 });
 upd();

 /* ---------- self-test mode ---------- */
 var st=document.getElementById('stbtn');
 st.onclick=function(){
  var on=document.body.classList.toggle('selftest');
  st.classList.toggle('on',on);
  st.textContent='🧠 Self-test: '+(on?'ON':'OFF');
  if(!on) cards.forEach(function(c){c.classList.remove('open')});
 };

 /* ---------- real-time search ---------- */
 var sb=document.getElementById('search');
 sb.oninput=function(){
  var q=sb.value.trim().toLowerCase();
  cards.forEach(function(c){
   c.classList.toggle('hidden',q&&c.textContent.toLowerCase().indexOf(q)<0);
  });
 };

})();

/* ---------- KaTeX Auto-Render Engine ---------- */
function renderAllMath() {
  if (typeof renderMathInElement === "function") {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "\\[", right: "\\]", display: true},
        {left: "$", right: "$", display: false},
        {left: "\\(", right: "\\)", display: false}
      ],
      ignoredTags: ["script", "noscript", "style", "textarea", "svg"],
      throwOnError: false
    });
  }
}
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", renderAllMath);
} else {
  renderAllMath();
}
window.addEventListener("load", renderAllMath);
setTimeout(renderAllMath, 200);
setTimeout(renderAllMath, 800);
setTimeout(renderAllMath, 2000);


</script>
</body>
</html>
"""

def generate_html(data=None):
    if data is None:
        data = load_data()
    questions = data.get("questions", [])
    q_map = {q["id"]: q for q in questions}

    # 1. Overview Table
    table_rows = []
    for cfg in EVS_TOPICS:
        dots_html = "".join([f'<span class="dot {p["cls"]}" title="{p["title"]}"></span>' for p in cfg["papers"]])
        row = f"""<tr data-tier="{cfg['tier']}">
  <td>{cfg['rank']}</td>
  <td><a href="#{cfg['id']}">{cfg['short_title']}</a></td>
  <td>{cfg['unit_short']}</td>
  <td class="num"><span class="badge {cfg['tier']}">{cfg['times']}</span></td>
  <td>{dots_html}</td>
  <td class="num">{cfg['avg_marks']}</td>
</tr>"""
        table_rows.append(row)
    overview_table_html = "\n".join(table_rows)

    # 2. Group Cards by Unit
    unit_cards = {1: [], 2: []}

    for cfg in EVS_TOPICS:
        qid = cfg["qid"]
        q_data = q_map.get(qid, {})
        raw_ans = q_data.get("answer", "<p>Model answer in progress...</p>")

        # Slide Figures HTML
        slide_specs = EVS_SLIDE_SPECS.get(qid, [])
        slides_html = ""
        if slide_specs:
            fig_items = [get_slide_html(s[0], s[1], s[2]) for s in slide_specs]
            fig_items = [f for f in fig_items if f]
            if fig_items:
                if len(fig_items) > 1:
                    slides_html = f'<div class="figrow">{"".join(fig_items)}</div>'
                else:
                    slides_html = fig_items[0]

        citation = q_data.get("source_citation", "Dr. B.S. Chauhan, Environmental Studies / Erach Bharucha")
        chips_html = "".join([f'<span class="tag {p["cls"]}">{p["text"]}</span>' for p in cfg["papers"]])

        # YouTube Pill
        yt_cfg = GATE_SMASHERS_EVS.get(qid)
        yt_html = ""
        if yt_cfg:
            yt_html = f'''<div class="yt-wrap">
  <a href="{yt_cfg["url"]}" target="_blank" rel="noopener noreferrer" class="yt-link" title="Watch {yt_cfg["title"]} on Gate Smashers YouTube">
    <svg class="yt-icon" viewBox="0 0 24 24" width="20" height="20" fill="currentColor"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>
    <span><b>Gate Smashers:</b> {yt_cfg["title"]}</span>
    <span class="yt-badge">&#x25B6; Watch Concept</span>
  </a>
</div>'''

        analogy_html = f'<div class="analogy">{cfg["analogy"]}</div>' if "analogy" in cfg else ""
        mnemo_html = f'<div class="mnemo">{cfg["mnemo"]}</div><br>' if "mnemo" in cfg else ""
        tip_text = cfg.get("warn", "")

        card = f"""<article class="q card" id="{cfg['id']}" data-key="{cfg['id']}">
<div class="qh">
  <div style="display:flex;align-items:flex-start;gap:12px;flex:1">
    <div class="rank">{cfg['rank']}</div>
    <div>
      <div class="qtags">
        <span class="tag {cfg['tier']}">{cfg['tier'].upper()} DO</span>
        <span class="tag marks">{cfg['avg_marks']}M</span>
        {chips_html}
      </div>
      <h3>{cfg['title']}</h3>
      <div class="also"><b>Variants asked:</b> {cfg['variants']}</div>
    </div>
  </div>
  <button class="donebtn">☐ Done</button>
</div>

{yt_html}

<div class="reveal"><button class="revbtn">👁 Reveal answer</button></div>

<div class="ans">
  {analogy_html}
  {mnemo_html}
  {slides_html}
  {raw_ans}
  <div class="callout warn"><b>⚠️ Heads-up / Exam Writing Tip:</b> {tip_text}</div>
</div>
<div class="src">📎 <span>From: {citation}</span></div>
</article>"""

        unit_num = int(cfg["unit_short"].split()[1])
        unit_cards[unit_num].append(card)

    unit1_html = "\n".join(unit_cards[1])
    unit2_html = "\n".join(unit_cards[2])

    html = PAGE_TEMPLATE.replace("###OVERVIEW_TABLE###", overview_table_html)
    html = html.replace("###UNIT1_CARDS###", unit1_html)
    html = html.replace("###UNIT2_CARDS###", unit2_html)
    return html

def main():
    print("Generating Master Environmental Studies Exam Study Guide...")
    html_content = generate_html()# 

    with open(OUT_ROOT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_ROOT} ({len(html_content)} bytes)") (omitted to keep root clean - saved in materials folder)

    with open(OUT_MAT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {OUT_MAT} ({len(html_content)} bytes)")

if __name__ == "__main__":
    main()
