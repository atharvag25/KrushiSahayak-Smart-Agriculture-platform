"""
Crop-specific agronomic profiles for 22 crops.
Used to inject accurate data into the Groq prompt so plans are crop-specific.
"""

CROP_PROFILES = {
    "wheat": {
        "name": "Wheat",
        "total_days": 120,
        "sowing_season": "Rabi (Oct–Nov)",
        "sowing_method": "Line sowing, 20 cm row spacing, 4–5 cm depth",
        "seed_rate": "100 kg/acre",
        "phases": ["Land Preparation", "Sowing & Germination", "Tillering & Vegetative Growth", "Jointing & Flowering", "Grain Filling & Harvest"],
        "phase_durations": "Days 1–14, Days 15–25, Days 26–60, Days 61–90, Days 91–120",
        "irrigation": "5 critical irrigations: Crown root initiation (Day 21), Tillering (Day 45), Jointing (Day 60), Flowering (Day 75), Grain filling (Day 90)",
        "fertilizer": "Basal: NPK 120:60:40 kg/ha. Top dress Urea 60 kg/ha at Day 21 (tillering). Second top dress 30 kg/ha at Day 45.",
        "key_pests": "Rust (yellow/brown/black), Aphids, Termites",
        "harvest_indicator": "When grains are hard, golden yellow, moisture 12–14%",
        "special_notes": "Avoid waterlogging. CRI stage irrigation most critical. Seed treatment with Thiram 2g/kg mandatory."
    },
    "rice": {
        "name": "Rice",
        "total_days": 150,
        "sowing_season": "Kharif (June–July)",
        "sowing_method": "Nursery 30 days, then transplanting 20×15 cm spacing, 2–3 seedlings per hill",
        "seed_rate": "20 kg/acre for nursery",
        "phases": ["Nursery Preparation", "Transplanting & Establishment", "Tillering", "Panicle Initiation & Booting", "Flowering & Grain Filling", "Maturity & Harvest"],
        "phase_durations": "Days 1–30, Days 31–45, Days 46–75, Days 76–100, Days 101–130, Days 131–150",
        "irrigation": "Maintain 5 cm standing water throughout. Drain field 10 days before harvest. Critical: Panicle initiation (Day 76), Flowering (Day 101)",
        "fertilizer": "Basal: DAP 50 kg/acre at transplanting. Top dress Urea 30 kg/acre at tillering (Day 50) and panicle initiation (Day 76). Potash 20 kg/acre at booting.",
        "key_pests": "Blast, Brown Plant Hopper (BPH), Stem Borer, Sheath Blight",
        "harvest_indicator": "When 80% grains turn golden/straw colored, moisture 20–25%",
        "special_notes": "Drain nursery bed 1 week before transplanting to harden seedlings. Zinc deficiency common — apply ZnSO4 25 kg/ha."
    },
    "maize": {
        "name": "Maize",
        "total_days": 90,
        "sowing_season": "Kharif (June–July) or Spring (Feb–March)",
        "sowing_method": "Direct sowing, ridge and furrow, 60×20 cm spacing, 3–4 cm depth",
        "seed_rate": "8 kg/acre (hybrid), 12 kg/acre (composite)",
        "phases": ["Land Preparation & Sowing", "Germination & Early Growth", "Vegetative Growth (V6–V12)", "Tasseling & Silking", "Grain Filling & Maturity"],
        "phase_durations": "Days 1–10, Days 11–20, Days 21–55, Days 56–70, Days 71–90",
        "irrigation": "4–5 irrigations: At sowing (Day 1), Knee-high stage (Day 25), Tasseling (Day 55 — MOST CRITICAL), Silking (Day 62), Grain filling (Day 75)",
        "fertilizer": "Basal: NPK 100:60:40 kg/ha. Top dress Urea 50 kg/ha at knee-high (Day 25). Second top dress 25 kg/ha at tasseling (Day 55).",
        "key_pests": "Fall Army Worm (FAW), Stem Borer, Leaf Blight, Downy Mildew",
        "harvest_indicator": "When husks turn brown/dry and kernels dent, moisture 25–30%",
        "special_notes": "Tasseling-silking stage most sensitive to moisture stress — never skip irrigation. Detassel 10% plants for hybrid seed."
    },
    "cotton": {
        "name": "Cotton",
        "total_days": 180,
        "sowing_season": "Kharif (May–June)",
        "sowing_method": "Ridge planting, 90×60 cm spacing (Bt cotton), 3–4 cm depth",
        "seed_rate": "1 kg/acre (Bt hybrid)",
        "phases": ["Land Preparation & Sowing", "Germination & Seedling", "Vegetative Growth", "Square & Bud Formation", "Flowering & Boll Development", "Boll Opening & Harvest"],
        "phase_durations": "Days 1–15, Days 16–30, Days 31–60, Days 61–90, Days 91–150, Days 151–180",
        "irrigation": "6–8 irrigations. Critical: Square formation (Day 65), Flowering (Day 95), Boll development (Day 120). Avoid irrigation during boll opening.",
        "fertilizer": "Basal: NPK 50:25:25 kg/acre. Top dress N 25 kg/acre at squaring (Day 65). Foliar spray of Boron 0.2% at flowering.",
        "key_pests": "Bollworm (Pink/American/Spotted), Whitefly, Jassid, Thrips, Aphids",
        "harvest_indicator": "When 60% bolls open, harvest in dry weather, 3–4 pickings",
        "special_notes": "Monitor bollworm from Day 60. Pheromone traps mandatory. Never use same insecticide class twice consecutively."
    },
    "sugarcane": {
        "name": "Sugarcane",
        "total_days": 365,
        "sowing_season": "February–March (spring) or October–November (autumn)",
        "sowing_method": "Trench planting, 90 cm row spacing, 3-bud setts, 5 cm deep",
        "seed_rate": "5,000–6,000 setts/acre (2.5 tonnes)",
        "phases": ["Field Preparation & Planting", "Germination & Establishment", "Tillering", "Grand Growth Phase", "Maturation", "Harvest"],
        "phase_durations": "Days 1–30, Days 31–60, Days 61–120, Days 121–270, Days 271–330, Days 331–365",
        "irrigation": "Every 7–10 days in summer, every 15 days in winter. Totals 25–30 irrigations. Stop 30 days before harvest.",
        "fertilizer": "N:P:K = 250:60:60 kg/ha split 4 times: at planting, 45, 90, 150 days. Trash mulching conserves moisture.",
        "key_pests": "Early Shoot Borer, Internode Borer, Red Rot, Smut, Wilt",
        "harvest_indicator": "Brix reading 18–20%, internodes yellowish-green, leaves dry",
        "special_notes": "De-trashing at Day 120 and Day 210 is essential. Ratoon crop possible for 2–3 years after first harvest."
    },
    "soybean": {
        "name": "Soybean",
        "total_days": 100,
        "sowing_season": "Kharif (June–July)",
        "sowing_method": "Line sowing, 45×5 cm spacing, 3–4 cm depth, seed inoculated with Rhizobium",
        "seed_rate": "25 kg/acre",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Flowering & Pod Set", "Pod Fill", "Maturity & Harvest"],
        "phase_durations": "Days 1–10, Days 11–35, Days 36–60, Days 61–85, Days 86–100",
        "irrigation": "Minimal — rainfed usually sufficient. Critical: Flowering (Day 40) and pod filling (Day 65) if dry spell occurs.",
        "fertilizer": "Basal only: NPK 20:60:40 kg/ha. No top dress nitrogen — Rhizobium fixes N. Sulfur 20 kg/ha beneficial.",
        "key_pests": "Girdle Beetle, Stem Fly, Leaf Eating Caterpillar, Yellow Mosaic Virus",
        "harvest_indicator": "When 95% pods turn yellow/brown, moisture 13–15%",
        "special_notes": "Rhizobium seed inoculation is MANDATORY — reduces nitrogen need. Never apply N fertilizer as it inhibits nodulation."
    },
    "groundnut": {
        "name": "Groundnut",
        "total_days": 120,
        "sowing_season": "Kharif (June–July) or Rabi (Nov–Dec irrigated)",
        "sowing_method": "Line sowing, 30×10 cm, 5 cm depth, shelled seed treated with fungicide",
        "seed_rate": "50 kg/acre (bold), 40 kg/acre (small)",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Flowering & Pegging", "Pod Development", "Maturity & Harvest"],
        "phase_durations": "Days 1–15, Days 16–35, Days 36–65, Days 66–100, Days 101–120",
        "irrigation": "7–9 irrigations. Critical: Pegging (Day 40 — MOST CRITICAL), Pod development (Day 70), Kernel filling (Day 90). Do not irrigate at harvest.",
        "fertilizer": "Basal: NPK 20:40:40 kg/ha. Gypsum 200 kg/acre at pegging (Day 40) — provides Ca for pod fill. No N top dress.",
        "key_pests": "Tikka leaf spot (early/late), Rust, Collar Rot, White Grub, Thrips",
        "harvest_indicator": "Inside of pod wall turns dark, inner skin turns pink, moisture 35–40%",
        "special_notes": "Gypsum application at pegging is CRITICAL for pod fill. Avoid waterlogging — causes collar rot."
    },
    "jowar": {
        "name": "Jowar (Sorghum)",
        "total_days": 110,
        "sowing_season": "Kharif (June–July) or Rabi (Oct–Nov)",
        "sowing_method": "Line sowing, 45×15 cm, 3–4 cm depth",
        "seed_rate": "5 kg/acre",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Panicle Initiation", "Flowering & Grain Set", "Maturity & Harvest"],
        "phase_durations": "Days 1–10, Days 11–45, Days 46–70, Days 71–90, Days 91–110",
        "irrigation": "4–5 irrigations: At sowing, vegetative (Day 25), panicle initiation (Day 50 — CRITICAL), flowering (Day 72), grain filling (Day 82).",
        "fertilizer": "Basal: NPK 80:40:40 kg/ha. Top dress Urea 40 kg/ha at knee-high (Day 30).",
        "key_pests": "Shoot Fly, Stem Borer, Midge, Grain Mold, Charcoal Rot",
        "harvest_indicator": "When grains are hard and moisture drops to 20%, heads drooping",
        "special_notes": "Drought tolerant but responds well to one irrigation at panicle initiation. Rabi jowar has better grain quality."
    },
    "bajra": {
        "name": "Bajra (Pearl Millet)",
        "total_days": 85,
        "sowing_season": "Kharif (June–July)",
        "sowing_method": "Line sowing, 45×15 cm, 2–3 cm depth",
        "seed_rate": "2.5 kg/acre (hybrid), 3 kg/acre (composite)",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Earhead Emergence", "Flowering & Grain Set", "Maturity"],
        "phase_durations": "Days 1–8, Days 9–35, Days 36–55, Days 56–70, Days 71–85",
        "irrigation": "3–4 irrigations: At sowing, earhead emergence (Day 40 — CRITICAL), grain filling (Day 60). Drought hardy otherwise.",
        "fertilizer": "Basal: NPK 60:30:30 kg/ha. Top dress Urea 30 kg/ha at knee-high (Day 25).",
        "key_pests": "Downy Mildew (Green ear), Ergot, Smut, Stem Borer",
        "harvest_indicator": "When earheads turn straw colored, moisture 20%",
        "special_notes": "Most drought tolerant cereal. Ideal for Rajasthan, Marathwada. Never waterlog — very sensitive."
    },
    "tur": {
        "name": "Tur (Pigeon Pea / Arhar)",
        "total_days": 180,
        "sowing_season": "Kharif (June–July)",
        "sowing_method": "Line sowing, 90×20 cm (sole), 3–5 cm depth, Rhizobium inoculated",
        "seed_rate": "6 kg/acre",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Branching", "Flowering & Pod Set", "Pod Fill", "Maturity & Harvest"],
        "phase_durations": "Days 1–12, Days 13–60, Days 61–100, Days 101–140, Days 141–165, Days 166–180",
        "irrigation": "4–5 irrigations only if needed: At sowing, branching (Day 65), flowering (Day 105 — CRITICAL), pod fill (Day 145).",
        "fertilizer": "Basal only: NPK 20:50:25 kg/ha. Rhizobium fixes N. Sulfur 20 kg/ha at sowing.",
        "key_pests": "Pod Borer (Helicoverpa), Maruca Pod Fly, Wilt, Sterility Mosaic",
        "harvest_indicator": "When 75% pods turn brown/black, harvest manually or by combine",
        "special_notes": "Deep taproot — drought tolerant. Wilt-resistant variety selection is critical in Maharashtra (Vidarbha)."
    },
    "chickpea": {
        "name": "Chickpea (Gram / Chana)",
        "total_days": 110,
        "sowing_season": "Rabi (Oct–Nov)",
        "sowing_method": "Line sowing, 30×10 cm, 7–10 cm depth, Rhizobium inoculated",
        "seed_rate": "30 kg/acre (desi), 40 kg/acre (kabuli)",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Flowering", "Pod Development", "Maturity & Harvest"],
        "phase_durations": "Days 1–15, Days 16–45, Days 46–70, Days 71–95, Days 96–110",
        "irrigation": "2–3 irrigations only: Pre-sowing, Flowering (Day 50 — CRITICAL), Pod fill (Day 75). Excess water causes vegetative growth, no pods.",
        "fertilizer": "Basal: NPK 20:40:20 kg/ha. No top dress N — Rhizobium fixes it. Sulfur 20 kg/ha beneficial.",
        "key_pests": "Pod Borer (Helicoverpa), Wilt, Dry Root Rot, Ascochyta Blight",
        "harvest_indicator": "When leaves dry, pods rattle on shaking, moisture 15–18%",
        "special_notes": "Excess irrigation = vegetative growth and no pods. Never irrigate after pod filling starts."
    },
    "mustard": {
        "name": "Mustard (Rapeseed)",
        "total_days": 110,
        "sowing_season": "Rabi (Oct–Nov)",
        "sowing_method": "Line sowing, 30–45 cm row spacing, 1–2 cm depth",
        "seed_rate": "2 kg/acre",
        "phases": ["Sowing & Germination", "Rosette Stage", "Stem Elongation", "Flowering", "Pod Fill & Maturity"],
        "phase_durations": "Days 1–10, Days 11–30, Days 31–55, Days 56–80, Days 81–110",
        "irrigation": "4–5 critical irrigations: At sowing, rosette (Day 25), flowering (Day 60 — CRITICAL), pod fill (Day 80), maturity (Day 95).",
        "fertilizer": "Basal: NPK 80:40:40 kg/ha + Sulfur 40 kg/ha (essential). Top dress Urea 40 kg/ha at rosette (Day 25).",
        "key_pests": "Aphid (major pest), White Rust, Alternaria Blight, Sclerotinia",
        "harvest_indicator": "When 75% pods turn yellow/straw, harvest immediately to avoid shattering",
        "special_notes": "Sulfur is CRITICAL for mustard — deficiency drastically reduces oil content. Aphid monitoring from Day 40 essential."
    },
    "onion": {
        "name": "Onion",
        "total_days": 150,
        "sowing_season": "Rabi (Oct–Nov) or Kharif (June–July)",
        "sowing_method": "Nursery 6–8 weeks, transplant at 15×10 cm spacing",
        "seed_rate": "3–4 kg/acre for nursery",
        "phases": ["Nursery Raising", "Transplanting & Establishment", "Vegetative Growth", "Bulb Development", "Maturity & Harvest"],
        "phase_durations": "Days 1–45, Days 46–65, Days 66–100, Days 101–135, Days 136–150",
        "irrigation": "Every 7–10 days. STOP irrigation 15 days before harvest for good bulb curing and shelf life.",
        "fertilizer": "Basal: NPK 50:50:50 kg/acre. Top dress N at 30 and 60 days after transplant. Avoid excess N after bulbing starts.",
        "key_pests": "Thrips (major), Purple Blotch, Stemphylium Blight, Basal Rot",
        "harvest_indicator": "When 50–75% tops fall over naturally (neck fall), moisture 80%",
        "special_notes": "Thrips are the #1 threat — spray Spinosad or Profenofos if >10 thrips/leaf. Stop irrigation 15 days before harvest."
    },
    "tomato": {
        "name": "Tomato",
        "total_days": 150,
        "sowing_season": "June–July (Kharif), Oct–Nov (Rabi), Jan–Feb (Summer)",
        "sowing_method": "Nursery 25–30 days, transplant 60×45 cm, stake/trellis for indeterminate varieties",
        "seed_rate": "150–200 g/acre",
        "phases": ["Nursery & Transplanting", "Establishment & Vegetative Growth", "Flowering", "Fruit Set & Development", "Harvest"],
        "phase_durations": "Days 1–35, Days 36–55, Days 56–75, Days 76–120, Days 121–150",
        "irrigation": "Drip irrigation preferred, every 2–3 days. Critical: Fruit set (Day 80 — water stress causes blossom drop).",
        "fertilizer": "Heavy feeder: NPK 120:60:60 kg/acre. Top dress every 15 days. Calcium spray to prevent Blossom End Rot.",
        "key_pests": "Fruit Borer, Leaf Curl Virus (whitefly-transmitted), Early/Late Blight, Root Knot Nematode",
        "harvest_indicator": "Harvest at breaker stage (25% red) for transport, full red for local market",
        "special_notes": "Blossom drop caused by temp >35°C or <10°C. Calcium nitrate spray (0.5%) prevents BER. Stake plants at Day 30."
    },
    "potato": {
        "name": "Potato",
        "total_days": 90,
        "sowing_season": "Rabi (Oct–Nov in plains), March–April (hills)",
        "sowing_method": "Ridge and furrow, 60×20 cm, whole seed tubers or cut pieces 40–50g, 5–7 cm depth",
        "seed_rate": "600–700 kg/acre",
        "phases": ["Planting & Emergence", "Vegetative Growth", "Tuber Initiation", "Tuber Bulking", "Maturity"],
        "phase_durations": "Days 1–20, Days 21–40, Days 41–55, Days 56–75, Days 76–90",
        "irrigation": "Every 7–10 days. Critical: Tuber initiation (Day 42) and bulking (Day 60). Hilling at Day 25 and Day 45.",
        "fertilizer": "Basal: NPK 120:80:100 kg/acre at planting. Top dress Urea 30 kg/acre at hilling (Day 25).",
        "key_pests": "Late Blight (most destructive), Early Blight, Aphids (PVY vector), Cut Worm, White Grub",
        "harvest_indicator": "When tops die naturally, skin sets firmly (doesn't peel with thumb pressure), moisture 80%",
        "special_notes": "Late Blight can destroy crop in 5–7 days in humid conditions. Preventive spray of Mancozeb from Day 30. Hilling is mandatory."
    },
    "grapes": {
        "name": "Grapes",
        "total_days": 365,
        "sowing_season": "Pruning in Oct (back pruning) and Jan (forward/fruit pruning)",
        "sowing_method": "Existing vineyard management — 3×3 m or 3×1.5 m spacing, trellis/bower system",
        "seed_rate": "Vegetative propagation — cuttings or grafted plants",
        "phases": ["Back Pruning & Rest", "Shoot Growth", "Forward Pruning", "Berry Set & Development", "Veraison & Ripening", "Harvest"],
        "phase_durations": "Days 1–60, Days 61–100, Days 101–130, Days 131–200, Days 201–280, Days 281–365",
        "irrigation": "Drip: 2–3 liters/vine/day in summer, reduce before harvest. Critical: Berry set (Day 140) and veraison (Day 210).",
        "fertilizer": "NPK 500:250:500 g/vine/year split in 3 doses. Boron + Zinc foliar sprays at fruit set.",
        "key_pests": "Downy Mildew, Powdery Mildew, Anthracnose, Mealy Bug, Thrips",
        "harvest_indicator": "When Brix >20° for table grapes, >22° for wine. Berries full colored and firm.",
        "special_notes": "Nashik region specific — Thompson Seedless most common. Ethephon spray for color development in colored varieties."
    },
    "banana": {
        "name": "Banana",
        "total_days": 365,
        "sowing_season": "June–July or Feb–March",
        "sowing_method": "Suckers or tissue culture plants, 1.5×1.5 m spacing (TC) or 2×2 m (suckers), 45 cm pit",
        "seed_rate": "1,200–1,800 plants/acre (TC)",
        "phases": ["Establishment", "Vegetative Growth (Sword Leaf Stage)", "Grand Growth", "Bunch Shooting", "Bunch Development", "Harvest"],
        "phase_durations": "Days 1–60, Days 61–150, Days 151–240, Days 241–270, Days 271–330, Days 331–365",
        "irrigation": "Drip: 10–15 liters/plant/day in summer. Never allow water stress during shooting and bunch fill.",
        "fertilizer": "NPK 200:60:300 g/plant/year. High K requirement. Fertigation every 15 days preferred.",
        "key_pests": "Panama Wilt (Fusarium), Sigatoka Leaf Spot, Banana Bract Mosaic Virus, Weevil Borer",
        "harvest_indicator": "When fruits fill 3/4 round, angularity disappears, 75% maturity for transport",
        "special_notes": "Tissue culture plants preferred for Panama Wilt-free production. De-suckering at Day 60 and 120 is mandatory."
    },
    "orange": {
        "name": "Orange (Nagpur Mandarin)",
        "total_days": 365,
        "sowing_season": "Two crops: Ambe Bahar (Feb–March), Mrig Bahar (June–July — main)",
        "sowing_method": "Existing orchard management — 6×6 m spacing, grafted plants on Rangpur Lime rootstock",
        "seed_rate": "Vegetative — grafted plants",
        "phases": ["Rest/Dormancy & Soil Prep", "Bahar Treatment & Flowering", "Fruit Set", "Fruit Development", "Coloring & Ripening", "Harvest"],
        "phase_durations": "Days 1–45, Days 46–90, Days 91–120, Days 121–240, Days 241–310, Days 311–365",
        "irrigation": "Withhold irrigation 45–60 days (Bahar treatment) to stress tree into flowering, then resume at flowering.",
        "fertilizer": "NPK 600:300:600 g/tree/year split in 3 doses: pre-flowering, post-fruit set, post-harvest.",
        "key_pests": "Citrus Psylla (Greening vector), Thrips, Scale Insects, Phytophthora Gummosis, Citrus Canker",
        "harvest_indicator": "Juice content >35%, TSS:Acid ratio >10:1, natural degreening (skin turns orange in cool nights)",
        "special_notes": "Nagpur GI-tagged. Bahar treatment timing is the most critical management decision. Psylla control essential for Greening prevention."
    },
    "mango": {
        "name": "Mango",
        "total_days": 365,
        "sowing_season": "Flowering Jan–Feb, Harvest May–July",
        "sowing_method": "Existing orchard — grafted plants 10×10 m spacing. Canopy management via pruning post-harvest.",
        "seed_rate": "Vegetative propagation — grafted plants",
        "phases": ["Post-harvest Pruning & Rest", "Flower Bud Differentiation", "Flowering", "Fruit Set & Early Development", "Fruit Development", "Ripening & Harvest"],
        "phase_durations": "Days 1–120, Days 121–180, Days 181–210, Days 211–240, Days 241–330, Days 331–365",
        "irrigation": "Stop irrigation Nov–Dec (bud differentiation). Resume at panicle emergence. Drip 30–40 liters/tree/day in summer.",
        "fertilizer": "NPK 1000:500:1000 g/tree/year: post-harvest (July), pre-flowering (Dec), post-fruit set (March).",
        "key_pests": "Mango Hopper (most critical at flowering), Fruit Fly, Anthracnose, Powdery Mildew, Stem Borer",
        "harvest_indicator": "Specific gravity >1.01, shoulder fills, skin color changes, lenticels prominent",
        "special_notes": "Alphonso (Hapus) — Ratnagiri/Devgad GI tag. Hopper control at flowering is the #1 priority. Never harvest in rain."
    },
    "coffee": {
        "name": "Coffee",
        "total_days": 365,
        "sowing_season": "Planting June–July, berries ripen Nov–Feb",
        "sowing_method": "Shade-grown, 2.5×2.5 m, pits 45×45×45 cm, with shade trees (Silver Oak)",
        "seed_rate": "600–700 plants/acre",
        "phases": ["Establishment & Shade Setup", "Vegetative Growth", "Flowering", "Berry Development", "Ripening", "Harvest & Processing"],
        "phase_durations": "Days 1–90, Days 91–200, Days 201–240, Days 241–310, Days 311–340, Days 341–365",
        "irrigation": "Rain-fed primarily. Supplemental irrigation at flowering if dry. Drip for young plants.",
        "fertilizer": "NPK 200:100:200 g/plant/year. Micronutrients: Boron, Zinc, Manganese foliar spray.",
        "key_pests": "White Stem Borer, Coffee Berry Borer, Leaf Rust (most common), Mealy Bug",
        "harvest_indicator": "Selective picking — only red ripe cherries. Brix >18% in berry juice.",
        "special_notes": "Shade management is critical — 30–40% shade ideal. Borer trapping from Day 200 mandatory."
    },
    "jute": {
        "name": "Jute",
        "total_days": 120,
        "sowing_season": "Kharif (March–May)",
        "sowing_method": "Broadcast or line sowing, 30 cm rows, 1–2 cm depth",
        "seed_rate": "5 kg/acre (line), 7 kg/acre (broadcast)",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Rapid Growth", "Fiber Development", "Harvest & Retting"],
        "phase_durations": "Days 1–10, Days 11–30, Days 31–70, Days 71–100, Days 101–120",
        "irrigation": "Mostly rainfed. 2–3 irrigations if dry: Germination, rapid growth (Day 35), fiber development (Day 75).",
        "fertilizer": "Basal: NPK 60:30:30 kg/ha. Top dress Urea 20 kg/ha at Day 30.",
        "key_pests": "Yellow Mite, Stem Rot, Root Knot Nematode, Semilooper Caterpillar",
        "harvest_indicator": "Harvest at 50% flowering for best fiber quality — do not wait for seed",
        "special_notes": "Harvest timing critical — delay reduces fiber quality. Retting in water for 20–30 days to extract fiber."
    },
    "lentil": {
        "name": "Lentil (Masoor)",
        "total_days": 110,
        "sowing_season": "Rabi (Oct–Nov)",
        "sowing_method": "Line sowing, 25–30 cm rows, 2–3 cm depth, Rhizobium inoculated",
        "seed_rate": "12 kg/acre",
        "phases": ["Sowing & Germination", "Vegetative Growth", "Flowering", "Pod Development", "Maturity"],
        "phase_durations": "Days 1–12, Days 13–40, Days 41–65, Days 66–90, Days 91–110",
        "irrigation": "2–3 irrigations: Pre-sowing, Flowering (Day 45 — CRITICAL), Pod fill (Day 70).",
        "fertilizer": "Basal: NPK 20:40:20 kg/ha. No top dress N. Rhizobium inoculation essential.",
        "key_pests": "Aphids, Pod Borer, Rust, Wilt, Root Rot",
        "harvest_indicator": "When 75% pods turn yellowish-brown, moisture 18%",
        "special_notes": "Cold tolerant. Frost at flowering can destroy crop. Rhizobium inoculation reduces N need significantly."
    },
    "watermelon": {
        "name": "Watermelon",
        "total_days": 90,
        "sowing_season": "Summer (Feb–March) or Kharif (June–July)",
        "sowing_method": "Pit method, 3×2 m spacing, 3–4 seeds/pit, thin to 2 plants, 1.5–2 cm depth",
        "seed_rate": "500 g/acre",
        "phases": ["Sowing & Germination", "Vine Growth", "Flowering", "Fruit Set", "Fruit Development & Maturity"],
        "phase_durations": "Days 1–12, Days 13–35, Days 36–50, Days 51–65, Days 66–90",
        "irrigation": "Every 5–7 days. REDUCE irrigation 10 days before harvest for sweetness. Critical: Fruit set (Day 55).",
        "fertilizer": "Basal: NPK 40:30:30 kg/acre. Top dress Urea 15 kg/acre at vine branching. K increases sweetness — extra 20 kg MOP at fruit set.",
        "key_pests": "Downy Mildew, Powdery Mildew, Fruit Fly, Red Pumpkin Beetle, Aphids",
        "harvest_indicator": "Tendril nearest fruit dries, thumping gives hollow sound, bottom turns cream/yellow, moisture <12%",
        "special_notes": "Pollinator bees essential for fruit set — avoid insecticide spray at flowering. Reduce irrigation before harvest increases Brix."
    },
    "muskmelon": {
        "name": "Muskmelon",
        "total_days": 90,
        "sowing_season": "Summer (Feb–March)",
        "sowing_method": "Pit or ridge, 2.5×1 m spacing, 2–3 seeds/pit, 1–2 cm depth",
        "seed_rate": "500 g/acre",
        "phases": ["Sowing & Germination", "Vine Growth", "Flowering & Pollination", "Fruit Set", "Ripening & Harvest"],
        "phase_durations": "Days 1–10, Days 11–35, Days 36–55, Days 56–70, Days 71–90",
        "irrigation": "Every 5–7 days. STOP irrigation 7 days before harvest — essential for aroma and sugar development.",
        "fertilizer": "NPK 40:30:40 kg/acre. Extra K (MOP 20 kg/acre) at fruit development improves aroma and sugar.",
        "key_pests": "Powdery Mildew, Downy Mildew, Fruit Fly, Aphids",
        "harvest_indicator": "Fruit separates from vine easily (abscission), aroma develops, skin turns cream, netting prominent",
        "special_notes": "Aroma develops only with water stress 7 days before harvest — this step is non-negotiable for quality."
    }
}


def get_crop_profile(crop_name: str) -> dict:
    """Get crop profile by name (case-insensitive, fuzzy match)."""
    crop_lower = crop_name.lower().strip()

    # Direct match
    if crop_lower in CROP_PROFILES:
        return CROP_PROFILES[crop_lower]

    # Partial match
    for key, profile in CROP_PROFILES.items():
        if key in crop_lower or crop_lower in key:
            return profile
        if profile["name"].lower() in crop_lower or crop_lower in profile["name"].lower():
            return profile

    return None


def get_all_crop_names() -> list:
    return [p["name"] for p in CROP_PROFILES.values()]
