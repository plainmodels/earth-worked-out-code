"""Write ec05/storyboard.json. Model numbers come from data.json (ingredients.py), so a re-run updates the narration."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; D = json.loads((H / "data.json").read_text())
R, Cc, dist, sens = D["runs"], D["cities"], D["dist_km"], D["sens"]
ci = lambda n: round(Cc[n]["index"] * 100)
mo = lambda n: round(Cc[n]["moist"] * 100)
LP, CS = D["layer_peaks"], D["country_share"]
mkm = lambda r: R[r]["hot_km2"] / 1e6
base, wall, nog, nolid = R["base_may"], R["wall"], R["no_gulf"], R["no_lid"]
plat = [s["peak_lat"] for s in sens]; plon = [s["peak_lon"] for s in sens]
latN = lambda x: f"{x:.1f}".rstrip("0").rstrip(".")
B = []
def beat(id, chapter, scene, p, text, visual, say=None):
    b = {"id": id, "chapter": chapter, "scene": scene, "p": p, "text": text, "visual": visual}
    if say: b["say"] = say
    B.append(b)
beat("b01", "", "ec05_map", {"layers": [["index", "index", 0.08]], "peak": "base_may", "head": "where three ingredients overlap · a model built from geography alone, no tornado records",
                             "side": ["No tornado data went into this map.", "Just three rules about air, and the shape of the continent."]},
     "This map was not made from tornado records. I made it from three simple rules about air, and the shape of North America. It lights up over the southern Great Plains. That is Tornado Alley. So the question is not where the tornadoes are. It is why the land puts them there.",
     "the overlap map fades in, peak marked")
beat("b02", "", "statement", {"lines": ["The United States: over 1,000 tornadoes a year.", "Canada, next door: around 100."], "accent": [1], "sub": "NOAA National Centers for Environmental Information, 1991 to 2020"},
     "The United States records more tornadoes than any other country, over a thousand a year on average. Canada, right next door, is a distant second, with around a hundred. Same continent, same storms crossing the border. Something about the geography concentrates them.",
     "statement")
beat("b03", "", "title", {"title": ["Why Tornado Alley", "is where it is"], "sub": "three ingredients, one continent, and what happens if you move them"},
     "Why Tornado Alley is where it is.", "title card")
beat("b04", "In this video", "bullets", {"head": "We will find out", "items": ["What the records say about Tornado Alley", "The three ingredients of a tornado-making storm", "A map built from those rules alone", "What happens if you change the geography"]},
     "We will find out what the records actually say about Tornado Alley, the ingredients a tornado-making storm needs, what a map built from those rules alone looks like, and what happens when you change the geography: take away the Gulf of Mexico, or build a wall along its coast.",
     "four bullets")
ch = "1 · The record"
beat("b05", ch, "quote", {"lines": ["Tornado Alley is a nickname invented by the media", "to refer to a broad area of relatively high", "tornado occurrence in the central United States."], "hl": [0, 2], "src": "NOAA National Severe Storms Laboratory, “Tornado Basics”", "src_short": "NSSL"},
     "First, what Tornado Alley is. NOAA's severe storms laboratory calls it a nickname invented by the media, for a broad area of relatively high tornado occurrence in the central United States. There is no official border, and different maps draw it differently, depending on what you count.",
     "NSSL quote")
beat("b06", ch, "statement", {"lines": ["Texas: 135 tornadoes a year.", "Kansas: 81.", "Kansas, per area: 10 per 10,000 square miles."], "accent": [0], "sub": "US National Weather Service, Wichita · averages for 1994 to 2023 and 2004 to 2023"},
     "The numbers are big. The National Weather Service office in Wichita lists Texas at a hundred and thirty five tornadoes a year, and Kansas second, at eighty one. Texas is also huge, so they count per area too: Kansas gets about ten a year for every ten thousand square miles, tied for third with Iowa and Illinois. And timing matters: in Kansas, April to June brings about seventy four percent of the year's tornadoes.",
     "statement")
ch = "2 · The ingredients"
beat("b07", ch, "quote", {"lines": ["In Tornado Alley, warm humid air from the Gulf of", "Mexico lies beneath cold dry air from the Rocky", "Mountains, creating an ideal environment"], "hl": [0, 1], "src": "NOAA, “Story map: Inside Tornado Alley”", "src_short": "NOAA"},
     "Here is NOAA's own one line explanation. In Tornado Alley, warm humid air from the Gulf of Mexico lies beneath cold dry air from the Rocky Mountains, creating an ideal environment for tornadoes to be born within thunderstorms.",
     "NOAA quote")
beat("b08", ch, "quote", {"lines": ["…an environment where winds are rapidly changing", "direction and speed with height (referred to as", "wind shear) and the atmosphere is unstable."], "hl": [0, 2], "src": "NOAA, “State of the Science Fact Sheet: Tornadoes, Climate Variability, and Climate Change” (2023)", "src_short": "NOAA"},
     "And NOAA's science fact sheet adds the last ingredient. Tornadoes typically form where the winds change direction and speed rapidly with height, which is called wind shear, and where the atmosphere is unstable. It puts the American record down to its unique geography: the Rocky Mountains, and the Gulf of Mexico next door.",
     "NOAA fact-sheet quote")
beat("b09", ch, "ec05_map", {"arrows": ["gulf", "west", "north", "jet"], "front": 0.1, "head": "the ingredients, in the order they arrive",
                             "side": ["Three kinds of air meet over the Plains.", "Moist from the south, dry from the west, cold from the north, and a fast jet stream above."]},
     "So picture the continent in spring. From the south, warm, moist air flows in off the Gulf of Mexico. From the west, dry air comes down off the high ground of the Rockies and the Mexican plateau, and slides over the top. From the north, cold air pushes down from Canada. And high above, the jet stream gives the winds their shear.",
     "map with four arrows and the mountain front")
ch = "3 · Three rules, one map"
beat("b10", ch, "ec05_map", {"layers": [["moist", "moist", 0.05]], "front": 0.05, "cities": ["Houston", "Oklahoma City", "Des Moines"] if "Houston" in Cc else ["Oklahoma City", "Des Moines"], "legend": ["moist", "none", "most moisture"],
                             "head": "rule 1: follow the low-level wind back south to the sea · warm seas carry more water · nothing crosses the high ground",
                             "side": ["Rule 1: moisture.", f"Oklahoma City is {dist['Houston-Oklahoma City']} km from Houston, with no mountains in between."]},
     f"So I turned that into three rules on a map. Rule one: moisture. From every point, I followed the low-level wind back to the south until it reached the sea. If that sea is warm, the air arrives moist, and it dries out the further it travels over land. And air that would have to cross the high ground carries nothing. Oklahoma City is only about {dist['Houston-Oklahoma City']} kilometres from the Gulf coast at Houston, with no mountains in the way. By this rule, air at Houston keeps {mo('Houston')} percent of the moisture it started with. Oklahoma City gets {mo('Oklahoma City')} percent. Wichita, {dist['Houston-Wichita']} kilometres inland, {mo('Wichita')}. Des Moines, {dist['Houston-Des Moines']:,} kilometres away, {mo('Des Moines')}.",
     "moisture layer")
beat("b11", ch, "ec05_map", {"layers": [["dry", "dry", 0.05]], "front": 0.02, "cities": ["Denver"], "legend": ["dry", "none", "most dry air aloft"],
                             "head": "rule 2: dry air aloft, strongest just east of the mountains, fading with distance",
                             "side": ["Rule 2: dry air on top.", "The line runs through Denver, which USGS places at the east front of the Rockies."]},
     "Rule two: dry air on top. West of this dashed line is high ground, a line I drew through Denver, which the US Geological Survey places at the east front of the Rockies. Air flowing east off that high ground is dry, and it rides over the moist layer. It is strongest just east of the mountains, and fades the further east you go.",
     "dry-air layer")
beat("b12", ch, "ec05_map", {"layers": [["jet", "jet", 0.05]], "legend": ["jet", "weak", "strongest winds aloft"], "head": "rule 3: a band of strong winds aloft, centred on 38°N in spring (my choice)",
                             "side": ["Rule 3: the jet stream.", "Strong winds aloft give storms shear, the twist that makes them rotate."]},
     "Rule three: the jet stream. A band of strong winds high up, which in spring I centred on thirty eight degrees north. That is my choice, not a measurement, and we will move it later. The shear it provides is what lets a thunderstorm start to rotate.",
     "jet layer")
beat("b13", ch, "ec05_map", {"layers": [["index", "index", 0.05]], "front": 0.02, "peak": "base_may", "cities": ["Dallas", "Oklahoma City", "Wichita", "Des Moines", "Chicago", "Atlanta", "Denver"],
                             "legend": ["index", "no overlap", "all three"], "head": "the three rules multiplied: high only where all three overlap",
                             "side": ["Multiply the three.", f"Peak: {latN(base['peak_lat'])}°N, {abs(base['peak_lon']):.1f}°W, north Texas."]},
     f"Now multiply the three. A place scores high only where all three are present at once. And this is the result. The peak is at about {latN(base['peak_lat'])} degrees north, over north Texas. Dallas scores {ci('Dallas')} out of a hundred, Oklahoma City {ci('Oklahoma City')}, Wichita {ci('Wichita')}. Atlanta, in the South, {ci('Atlanta')}. Des Moines {ci('Des Moines')}, Chicago {ci('Chicago')}. Denver, right at the foot of the mountains, Los Angeles and Boston: zero.",
     "overlap map with cities")
beat("b14", ch, "statement", {"lines": ["The rules put it on the Plains,", "spreading into the Midwest and the South."], "accent": [0], "sub": "NOAA: most susceptible are the Great Plains, Midwest, and South"},
     "That is close to what NOAA says: the areas most susceptible are the Great Plains, the Midwest and the South. It is not perfect. My peak sits too far south, and it rates Iowa and Illinois far lower than Kansas, though by area they get about as many tornadoes. Three rules cannot capture everything. But they put the alley on the right part of the continent.",
     "statement")
beat("b14a", ch, "ec05_four", {"tiles": [["moist", "Moisture alone", "strongest on the Gulf coast", None, "moist"], ["dry", "Dry air aloft alone", "strongest along the mountain front", None, "dry"],
                                        ["jet", "Jet stream alone", "a band along 38°N", None, "jet"], ["index", "All three together", f"peak {latN(LP['index']['lat'])}°N {abs(LP['index']['lon']):.0f}°W"]],
                              "peaks": [None, None, None, LP["index"]], "foot": "each map: one rule on its own · only the product has a single peak"},
     "Here is why the multiplying matters. Each rule on its own points somewhere else. Moisture alone is strongest right along the Gulf coast. The dry air alone is strongest hard against the mountains, all along their foot. The jet alone is a band right across the country, as strong over the Atlantic coast as over the Plains. None of them is strongest where the alley is. Only where all three overlap does the map light up over the Plains. Tornado Alley is not where any one ingredient is strongest. It is where none of them is missing.",
     "four single-ingredient maps")
beat("b14b", ch, "ec05_map", {"layers": [["index", "index", 0.02]], "cities": ["Winnipeg", "Wichita"], "head": "the same overlap, split by country · area-weighted, Natural Earth borders",
                              "side": [f"United States: {CS['USA'] * 100:.1f}% of the overlap.", f"Canada: {CS['CAN'] * 100:.1f}%. Mexico: {CS['MEX'] * 100:.1f}%."]},
     f"One more test against the records. Add up the overlap inside each country's borders. The United States holds {CS['USA'] * 100:.1f} percent of it. Canada, {CS['CAN'] * 100:.1f} percent. Mexico, {CS['MEX'] * 100:.1f}. That matches the direction of the records: NOAA's figures put the United States at over a thousand tornadoes a year and Canada at around a hundred. But it overdoes it. The real ratio is about twelve to one, and my map's is closer to a hundred to one. Canada's prairies, around Winnipeg, do get tornadoes, and my rules dry the air out too quickly by the time it gets that far north.",
     "overlap map, country shares")
ch = "4 · Change the map"
beat("b15", ch, "ec05_map", {"layers": [["index_no_gulf", "index", 0.05]], "nogulf": True, "front": 0.02, "peak": "no_gulf", "legend": ["index", "no overlap", "strong as today"],
                             "head": "same rules, but the Gulf of Mexico is made cold", "side": ["Take away the warm Gulf.", f"The strongest overlap falls to {round(nog['max'] / base['max'] * 100)}% of today's."]},
     f"Now the fun part: change the geography and run it again. First, make the Gulf of Mexico cold. The moisture that feeds the Plains disappears. What is left is a weak glow near the Atlantic coast, at {round(nog['max'] / base['max'] * 100)} percent of today's strongest overlap. Tornado Alley simply does not form.",
     "no-Gulf map")
beat("b16", ch, "ec05_map", {"layers": [["index_wall", "index", 0.05]], "wall": True, "front": 0.02, "legend": ["index", "no overlap", "strong as today"],
                             "head": "same rules, warm Gulf, but an imaginary mountain wall along the coast", "side": ["Build a wall along the coast.", f"The hot zone shrinks from {mkm('base_may'):.2f} to {mkm('wall'):.2f} million km²."]},
     f"Second: keep the warm Gulf, but build an imaginary mountain range along its coast, running east to west. Now the moist air cannot get inland. The area of strong overlap shrinks from about {mkm('base_may'):.1f} million square kilometres to {mkm('wall'):.2f} million, a thin strip along the shore. The mountains of North America run north to south, so nothing like this wall exists. The Gulf's air has an open road north.",
     "wall map")
beat("b17", ch, "ec05_map", {"layers": [["index_no_lid", "index", 0.05]], "front": 0.02, "peak": "no_lid", "legend": ["index", "no overlap", "strong as today"],
                             "head": "same rules, but no special dry air off the high ground", "side": ["Remove the dry air from the west.", "The peak leaves the Plains for the Southeast coast."]},
     f"Third: keep the Gulf, but take away the dry air coming off the high ground, so the second rule is the same everywhere. Now nothing picks out the Plains. The overlap smears east, and its peak moves to the Southeast, near the Atlantic coast, at {round(nolid['max'] / base['max'] * 100)} percent of today's strength. It is the mountains to the west that pin the alley to the Plains.",
     "no-lid map")
beat("b18", ch, "ec05_four", {"tiles": [["index", "Real geography", f"{mkm('base_may'):.2f} million km²"], ["index_no_gulf", "Cold Gulf", "none" if mkm('no_gulf') == 0 else f"{mkm('no_gulf'):.2f} million km²", "nogulf"],
                                       ["index_wall", "Wall along the coast", f"{mkm('wall'):.2f} million km²", "wall"], ["index_no_lid", "No dry air from the west", "peak moves to the Southeast"]],
                             "foot": "area where the overlap is at least half of today's strongest · same three rules each time"},
     "Side by side. The real geography makes a broad alley across the Plains. A cold Gulf makes none. A wall along the coast makes a strip. No dry air from the west sends it to the Southeast. Each piece of the continent is doing a job.",
     "four maps side by side")
ch = "5 · The moving alley"
beat("b19", ch, "ec05_jet", {},
     f"Finally, the jet stream. In my rules it sits at thirty eight degrees north. Move it, the way the real jet moves north as summer comes, and the overlap follows: from {latN(R['jet_32']['peak_lat'])} degrees with the jet far south, to {latN(R['jet_42']['peak_lat'])}, to {latN(R['jet_46']['peak_lat'])} degrees with the jet at forty six. It also fades as it goes. With the jet at forty two degrees, the area of strong overlap is only {mkm('jet_42'):.2f} million square kilometres, and at forty six, nowhere reaches half of today's strength, because the jet has moved away from the moist air the Gulf can supply.",
     "the overlap moving north with the jet")
beat("b20", ch, "quote", {"lines": ["The U.S. tornado threat shifts from the Southeast in the", "cooler months of the year, toward the southern and central", "Plains in May and June, and the northern Plains and Midwest"], "hl": [1, 2], "src": "NOAA National Severe Storms Laboratory, “Tornado Basics”", "src_short": "NSSL"},
     "That is the pattern the records show. NSSL describes the threat shifting from the Southeast in the cooler months, to the southern and central Plains in May and June, and to the northern Plains and the Midwest in early summer. Tornado Alley is not a fixed place. It is wherever the ingredients meet, and they meet further north as the year goes on.",
     "NSSL quote on the seasonal shift")
beat("b21", "6 · Is it the rules, or me?", "table", {"head": "same model, my two distances changed: how far moisture reaches inland, and how far the dry air reaches east",
                         "hdr": ["moisture reach", "dry-air reach", "peak"], "cols": [0, 420, 840],
                         "rows": [[f"{s['LM']:.0f} km", f"{s['LD']:.0f} km", f"{latN(s['peak_lat'])}°N {abs(s['peak_lon']):.1f}°W"] for s in sens], "hl": [4], "lh": 62,
                         "foot": "the highlighted row is the one used in this video"},
     f"Was that just my choice of numbers? I picked two distances: how far moisture reaches inland, and how far the dry air reaches east. So I ran all nine combinations of three values each. The peak always lands between {latN(min(plat))} and {latN(max(plat))} degrees north, and between {abs(max(plon)):.1f} and {abs(min(plon)):.1f} degrees west: in Texas, or just across the Red River in southern Oklahoma, every time. The location is robust; it is just a little too far south.",
     "table of nine runs")
beat("b22", "Limits", "bullets", {"head": "Limits", "numbered": True, "items": ["A map of ingredients, not a weather model", "My distances, jet position and mountain line are choices", "Too far south; too low for Iowa, Illinois and Canada"]},
     "The limits. This is a map of ingredients, not a weather model: there are no storms in it, no days, no fronts moving. The two distances, the jet position and the mountain line are my choices, and the warm-sea rule is crude. And against the records, it puts the peak too far south, and rates Iowa, Illinois and Canada too low. A real forecast model, run day by day, would do far better. But it would not make the geography this easy to see.",
     "numbered limits")
beat("b23", "Three things", "bullets", {"head": "Three things", "numbered": True, "items": ["Moist air from the Gulf has an open road north", "Dry air off the Rockies rides over it", "Where they meet the jet stream, the alley forms"]},
     "Three things. The warm Gulf of Mexico has an open road north, because North America's mountains run north to south. Dry air off the Rockies rides over the top of that moist air. And where those two meet the jet stream, the alley forms, moving north as the year goes on.",
     "numbered summary")
beat("b24", "", "endcard", {"next_label": "Next on Earth Worked Out", "next": ["What actually moves", "when an earthquake hits"]},
     "This is Earth Worked Out: real physics, run on screen. The model and the map code are linked below. Next time: what actually moves when an earthquake hits.",
     "end card with space for YouTube end-screen elements")
sb = {"episode": "ec05", "title": "Why Tornado Alley Is Where It Is", "voice": "af_bella", "lang": "en-us", "speed": 0.95, "gap": 0.6, "tail": 11, "beats": B}
(H / "storyboard.json").write_text(json.dumps(sb, indent=1, ensure_ascii=False))
print(len(B), "beats", sum(len(b["text"].split()) for b in B), "words")
