"""Write ec04/storyboard.json. Numbers come from data.json (the parcel model), so a re-run updates the narration."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; D = json.loads((H / "data.json").read_text())
cu, ordi, mul, sup = D["cases"]; SW = {s["Td0"]: s for s in D["sweep"]}
km = lambda m: f"{m / 1000:.1f}".rstrip("0").rstrip(".")
kmh = lambda w: round(w * 3.6)
B = []
def beat(id, chapter, scene, p, text, visual, say=None):
    b = {"id": id, "chapter": chapter, "scene": scene, "p": p, "text": text, "visual": visual}
    if say: b["say"] = say
    B.append(b)
beat("b01", "", "ec04_clouds", {"ks": [0, 3], "head": "same physics, two afternoons · from the model"},
     f"These two clouds come from the same few lines of physics. The only differences are how humid the air is near the ground, and how much the wind changes with height. One is a fair weather cumulus, {km(cu['top_e'] - cu['base'])} kilometres deep. The other is a supercell: its top is {km(sup['top_e'])} kilometres up, and the air inside it rises at {sup['w_e']:.0f} metres a second or more.",
     "two clouds grow: cumulus and supercell")
beat("b02", "", "statement", {"lines": ["Every kind of storm", "is one parcel of air,", "asked two questions."], "accent": [2]},
     "Every kind of storm, from a harmless puff to a supercell, comes from one rising parcel of air and the answers to two questions. How much fuel does it have, and what does the wind do to it?",
     "statement")
beat("b03", "", "title", {"title": ["Every kind of storm,", "simulated from the air up"], "sub": "one parcel model, four skies"},
     "Every kind of storm, simulated from the air up.", "title card")
beat("b04", "In this video", "bullets", {"head": "We will find out", "items": ["Why warm, humid air rises on its own", "How much fuel a storm has, in one number", "Why real updrafts are slower than the theory", "How a warm layer can hold a storm back", "How wind turns a thunderstorm into a supercell"]},
     "We will find out why warm, humid air rises on its own, how to measure a storm's fuel in one number, why real updrafts are slower than the theory says, how a warm layer of air can hold a storm back, and how the wind turns an ordinary thunderstorm into a supercell.",
     "four bullets")
ch = "1 · One parcel of air"
beat("b05", ch, "equation", {"label": "the rule behind every storm", "eq": "warmer than around it → it rises", "where": ["a rising parcel cools as it expands", "once it is saturated, condensation heats it back up"], "foot": "the whole model is this rule, applied every 20 metres"},
     "The rule behind every storm is simple. A parcel of air that is warmer than the air around it is lighter, so it rises. As it rises it expands and cools. But humid air has a trick: once it cools to its dew point, water vapour condenses into cloud, and condensing releases heat. So humid air cools more slowly as it climbs, and can stay warmer than its surroundings all the way up.",
     "equation card")
beat("b06", ch, "ec04_sounding", {"k": 0},
     f"Here is my model on a calm summer afternoon, twenty six degrees at the ground. The black line is the temperature of the air around us. The green line is a parcel rising from the ground. It forms a cloud at {km(cu['base'])} kilometres, rises a little further, and then hits a warm layer, an inversion, that stops it. The result is a small cloud with a flat base, about {km(cu['top_e'] - cu['base'])} kilometres deep.",
     "sounding: cumulus case")
beat("b06b", ch, "table", {"head": "cloud base: the model against the FAA's rule of thumb (temperature–dew point gap ÷ 4.4 °F × 1,000 ft)", "hdr": ["afternoon", "gap", "model", "FAA rule"], "cols": [0, 560, 800, 1080],
                         "rows": [[c["name"], f"{c['T0'] - c['Td0']} °C", f"{c['base']:,.0f} m", f"{c['base_rule']:,} m"] for c in (cu, ordi, sup)], "foot": "rising air closes the gap between temperature and dew point at about 2.4 °C per 300 m"},
     f"A quick check that the model is honest. Pilots estimate cloud base with a rule from the FAA: rising air closes the gap between its temperature and its dew point by four point four Fahrenheit degrees every thousand feet. For our calm afternoon that rule says {cu['base_rule']:,} metres; the model says {cu['base']:,.0f}. For the thunderstorm, {ordi['base_rule']:,} against {ordi['base']:,.0f}. For the supercell, {sup['base_rule']:,} against {sup['base']:,.0f}.",
     "table: model cloud base vs FAA rule")
beat("b07", ch, "quote", {"lines": ["…scattered cumulus clouds showing little vertical growth", "on an otherwise sunny day used to be termed", "“cumulus humilis” or “fair weather cumulus”…"], "hl": [0], "src": "US National Weather Service, Louisville, “Cloud Classification”", "src_short": "NWS"},
     "Meteorologists call that a fair weather cumulus: scattered clouds with little vertical growth on an otherwise sunny day. Same physics as a thunderstorm. It just runs out of fuel, and hits a lid.",
     "NWS quote")
ch = "2 · The fuel"
beat("b08", ch, "ec04_sounding", {"k": 1},
     f"Now a hotter, more humid afternoon: thirty degrees, dew point seventeen, and no lid. The parcel forms a cloud at {km(ordi['base'])} kilometres and keeps going, warmer than its surroundings, until {km(ordi['el'])} kilometres. The red area between the two lines is its fuel. Meteorologists call it CAPE: convective available potential energy. Here it is {ordi['cape']:,} joules for every kilogram of air.",
     "sounding: thunderstorm case, CAPE shaded")
beat("b09", ch, "hbars", {"head": "fuel (CAPE) by the dew point at the ground · 31 °C air · from the model",
                         "rows": [{"label": f"dew point {t} °C", "value": SW[t]["cape"], "txt": f"{SW[t]['cape']:,} J/kg", "col": "#d9552c" if SW[t]["cape"] >= 2000 else "#1f6f8b"} for t in [12, 15, 18, 21, 24]],
                         "max": 5600, "step": 0.12, "foot": "ground temperature fixed at 31 °C; only the moisture changes"},
     f"Fuel depends enormously on moisture. Keep the ground at thirty one degrees and change only the dew point. At twelve degrees there is almost nothing: {SW[12]['cape']} joules per kilogram. At fifteen, {SW[15]['cape']}. At eighteen, {SW[18]['cape']:,}. At twenty one, {SW[21]['cape']:,}. At twenty four, {SW[24]['cape']:,}. Twelve degrees of dew point, seven hundred times the energy.",
     "bars: CAPE by dew point")
beat("b10", ch, "equation", {"label": "fuel into speed", "eq": "w = √(2 × CAPE)", "where": ["all the fuel turned into upward motion", "an upper limit: nothing slows the parcel down"], "foot": f"{ordi['cape']:,} J/kg gives {ordi['w_th']:.0f} m/s"},
     f"Fuel turns into speed. If every joule went into lifting the parcel, its top speed would be the square root of two times CAPE. For our thunderstorm that is {ordi['w_th']:.0f} metres a second, about {kmh(ordi['w_th'])} kilometres an hour, straight up. My model reaches exactly that when nothing slows the parcel down, which is a good check that the bookkeeping is right.",
     "equation card")
ch = "3 · Why real updrafts are slower"
beat("b11", ch, "ec04_sounding", {"k": 1, "entrain": True},
     f"But real rising air is not sealed in a bag. It mixes with the drier air around it, and every bit of mixing steals warmth and moisture. Let the parcel swap ten percent of itself with its surroundings for every kilometre it climbs, and the top speed drops from {ordi['w_u']:.0f} to {ordi['w_e']:.0f} metres a second, and the cloud top from {km(ordi['top_u'])} to {km(ordi['top_e'])} kilometres.",
     "sounding with entrainment")
beat("b12", ch, "quote", {"lines": ["Supercells are highly organized storms characterized by", "updrafts that can attain speeds of over 100 mph (160 km/h)…"], "hl": [1], "src": "NOAA JetStream, “Types of Thunderstorms”", "src_short": "NOAA",
                          "foot": f"the model's supercell: {sup['w_e']:.0f} m/s mixed, {sup['w_u']:.0f} m/s unmixed ({kmh(sup['w_e'])} to {kmh(sup['w_u'])} km/h)"},
     f"How does that compare with real storms? NOAA says supercell updrafts can top a hundred miles an hour, a hundred and sixty kilometres an hour. My supercell sits on either side of that: {kmh(sup['w_e'])} kilometres an hour with mixing, {kmh(sup['w_u'])} without. Real updrafts live somewhere between the sealed bag and the leaky one. And remember the last episode: in my hail model, stones only grew past a baseball once the updraft reached about fifty metres a second. Of these four skies, only the supercell comes close.",
     "NOAA quote")
ch = "4 · The lid"
CP = {c["dT"]: c for c in D["cap"]}; c2 = CP[2]; fired = lambda c, w: c["fires"][str(w)]
beat("b13a", ch, "quote", {"lines": ["…a layer of relatively warm air aloft, usually several", "thousand feet above the ground, which suppresses", "or delays the development of thunderstorms."], "hl": [1, 2], "src": "US National Weather Service glossary, “Capping Inversion”", "src_short": "NWS",
                           "foot": "the cap: warm air sitting on top of the cooler, humid air below"},
     "Before the wind, there is one more thing a sky can do to a storm: put a lid on it. Forecasters call it the cap. The National Weather Service defines it as a layer of relatively warm air aloft, usually several thousand feet up, which suppresses or delays thunderstorms.",
     "NWS quote")
beat("b13b", ch, "ec04_sounding", {"cap": 0, "k": 3},
     f"Here is the supercell afternoon again, with one change: a layer two degrees warmer, sixteen hundred metres up. A thermal rising at two metres a second reaches the cloud base, then meets the warm layer and stops at {km(D['capcases'][0]['top_u'])} kilometres. Above the lid the fuel has not gone away: {c2['cape']:,} joules per kilogram are still waiting, just out of reach.",
     "sounding: capped, the thermal stalls")
beat("b13c", ch, "ec04_sounding", {"cap": 1, "k": 3},
     f"To get through, the air has to be pushed through the cold gap below the lid, and that takes energy. Forecasters call it CIN, convective inhibition. Here it is {c2['cin']} joules per kilogram, which means the air needs an upward speed of about {c2['w_needed']:.0f} metres a second to coast through. Give it fifteen, and the storm explodes: free rising from {km(c2['lfc'])} kilometres, top at {km(D['capcases'][1]['top_u'])}.",
     "sounding: pushed at 15 m/s, it breaks through")
beat("b13d", ch, "table", {"head": "the supercell afternoon with a warm layer at 1.6 km · from the model", "hdr": ["warm layer", "fuel above", "inhibition", "push needed", "10 m/s push", "20 m/s push"], "cols": [0, 260, 520, 780, 1040, 1290],
                           "rows": [[f"+{c['dT']} °C", f"{c['cape']:,} J/kg", f"{c['cin']} J/kg", f"{c['w_needed']:.0f} m/s", "storm" if fired(c, 10) else "nothing", "storm" if fired(c, 20) else "nothing"] for c in D["cap"]], "x0": 200, "lh": 74,
                           "foot": "push needed = √(2 × inhibition); the last two columns are separate runs of the model"},
     f"Make the lid stronger, one degree at a time. With no lid, a gentle thermal is enough. One degree: a push of {CP[1]['w_needed']:.0f} metres a second. Two degrees: {CP[2]['w_needed']:.0f}. Three: {CP[3]['w_needed']:.0f}. Four: {CP[4]['w_needed']:.0f}, and even a twenty metre a second push fails. The last two columns are separate model runs with a real push, and they agree with the formula every time: the square root of twice the inhibition.",
     "table: cap strength, fuel, inhibition, push needed, outcomes")
beat("b13e", ch, "quote", {"lines": ["Three basic ingredients are required for a thunderstorm to form:", "moisture, rising unstable air…, and a lifting mechanism", "to provide the “nudge.”"], "hl": [1, 2], "src": "NOAA National Severe Storms Laboratory, “Thunderstorm Basics”", "src_short": "NSSL",
                           "foot": "lift: hills and mountains, or where warm and cold, or wet and dry, air bump together"},
     "That is why NSSL lists three ingredients for a thunderstorm: moisture, unstable air, and a lifting mechanism to provide the nudge. The nudge comes from hills and mountains, or from places where warm and cold air, or wet and dry air, bump together. And the lid does something sinister while it holds. The weather service notes that air below the cap can keep warming and moistening. So a capped afternoon can keep building fuel, and then release it all at once wherever something finally lifts it.",
     "NSSL quote")
ch = "5 · The second question: wind"
beat("b13", ch, "ec04_clouds", {"ks": [1, 2, 3], "tilt": True},
     f"Fuel decides how strong a storm can be. The wind decides what kind of storm it becomes. To see how, I let the rising air drift with the wind at every height as it climbs, using the slower, mixed updraft. Here are three storms with the same fuel or more. The first has almost no change of wind with height: its rising air drifts only {km(ordi['tilt'])} kilometres sideways on the way up. The second has a wind that strengthens to {mul['U6']} metres a second at six kilometres: {km(mul['tilt'])} kilometres of drift. The third, {sup['U6']} metres a second: the updraft leans {km(sup['tilt'])} kilometres downwind.",
     "three tilted clouds with drift labels")
beat("b14", ch, "quote", {"lines": ["With rain falling back into the updraft,", "the supply of rising moist air is cut-off,", "and the life of the single cell thunderstorm is short."], "hl": [0, 2], "src": "NOAA JetStream, “Types of Thunderstorms”", "src_short": "NOAA"},
     "That lean matters because of rain. In an upright storm, rain falls straight back down through the updraft. As NOAA puts it, with rain falling back into the updraft, the supply of rising moist air is cut off, and the life of the storm is short. That is the ordinary, popcorn thunderstorm: up and gone within an hour or so.",
     "NOAA quote")
beat("b15", ch, "quote", {"lines": ["A supercell is a long-lived (greater than 1 hour)", "and highly organized storm feeding off an updraft…", "that is tilted and rotating."], "hl": [2], "src": "NOAA National Severe Storms Laboratory, “Thunderstorm Types”", "src_short": "NSSL",
                          "foot": "multicell: new updrafts form along the edge of the rain-cooled air"},
     "Tilt the updraft and the rain falls beside it instead of into it, so the storm can keep feeding. With some tilt you get a multicell: old cells rain out while new ones grow along the edge of their cold outflow. With a lot, you get a supercell, which NSSL describes as long lived, highly organised, and feeding off an updraft that is tilted and rotating.",
     "NSSL quote")
ch = "6 · The map of storms"
beat("b16", ch, "ec04_regime", {},
     f"Put the two questions on one chart: fuel up the side, wind change along the bottom. Forecasters combine them into one ratio, the bulk Richardson number, fuel divided by wind change squared. Studies of simulated storms found supercells most likely when it is between fifteen and forty five, and multicells above that. My multicell lands at {mul['brn']:.0f}. My supercell at {sup['brn']:.0f}. My ordinary storm lands in the multicell zone too, at {ordi['brn']:.0f}: this ratio cannot tell a storm with almost no wind change from a multicell. That difference is the tilt we just saw. And the National Weather Service's rule of thumb, more than forty knots of wind change in the lowest six kilometres, sits right where the supercells begin.",
     "regime chart with BRN lines and the cases")
beat("b17", ch, "statement", {"lines": ["Fuel sets how strong.", "Wind sets what kind."], "accent": [1], "sub": "the same parcel, four different skies"},
     "So that is the whole family. Fuel sets how strong a storm can be. Wind sets what kind of storm it becomes. A cumulus, a popcorn storm, a multicell line and a supercell are the same parcel of air, in four different skies.",
     "statement")
beat("b18", "Limits", "bullets", {"head": "Limits", "numbered": True, "items": ["One parcel, not a whole storm", "Mixing is one fixed number, ten percent per km", "Wind changes in speed only, not direction", "Cloud tops are where the rising air stops"]},
     "The limits. This is one parcel of air, not a simulated storm, so it cannot make rain, outflow or rotation. The cloud tops are simply where my rising parcel stops; real anvils spread out and overshoot. Mixing is one fixed number, which real storms do not obey. And my wind only changes speed with height. NOAA says supercells do best when the wind also turns with height, which helps the whole cloud rotate, and my model has no rotation at all.",
     "numbered limits")
beat("b19", "Three things", "bullets", {"head": "Three things", "numbered": True, "items": ["Humid air rises because condensing water heats it", "Fuel (CAPE) sets how strong a storm can be", "Wind change with height sets what kind it becomes"]},
     "Three things. Humid air keeps rising because condensing water heats it. The fuel, CAPE, sets how strong a storm can be. And the change of wind with height sets what kind of storm it becomes.",
     "numbered summary")
beat("b20", "", "endcard", {"next_label": "Next on Earth Worked Out", "next": ["Why Tornado Alley", "is where it is"]},
     "This is Earth Worked Out: real physics, run on screen. The model's code is linked below. Next time: why Tornado Alley is where it is.",
     "end card with space for YouTube end-screen elements")
sb = {"episode": "ec04", "title": "Every Kind of Storm, Simulated From the Air Up", "voice": "am_michael", "lang": "en-us", "speed": 0.95, "gap": 0.6, "tail": 11, "beats": B}
(H / "storyboard.json").write_text(json.dumps(sb, indent=1, ensure_ascii=False))
print(len(B), "beats", sum(len(b["text"].split()) for b in B), "words")
