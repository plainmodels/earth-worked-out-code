"""Write ec03/storyboard.json. Numbers come from data.json (the hail simulations), so a re-run updates the narration."""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent; D = json.loads((H / "data.json").read_text())
R = {r["W"]: r for r in D["runs"]}; V = {v["D_mm"]: v for v in D["vt"]}
kmh = lambda w: round(w * 3.6)
B = []
def beat(id, chapter, scene, p, text, visual, say=None):
    b = {"id": id, "chapter": chapter, "scene": scene, "p": p, "text": text, "visual": visual}
    if say: b["say"] = say
    B.append(b)
r60, r40, r70 = R[60], R[40], R[70]
beat("b01", "", "hailstorm", {"W": 60, "to": 0.92},
     f"This is a five millimetre speck of ice inside a thunderstorm, in a simulation I wrote. Watch it. It drifts into the storm, is carried up, and every second it collects a little more frozen water. After {r60['best_min']} minutes it is {r60['best_mm']:.0f} millimetres across, bigger than a baseball, and only then does it fall.",
     "the largest stone's path through the 60 m/s storm, growing")
beat("b02", "", "statement", {"lines": ["A hailstone grows for as long", "as the storm can hold it up.", "So how strong is the storm?"], "accent": [2]},
     "A hailstone grows for exactly as long as the storm can hold it in the air. So the size of the hail is really a measurement of the storm. Let's work out how strong a storm has to be.",
     "statement")
beat("b03", "", "title", {"title": ["Why hail can grow bigger", "than a baseball"], "sub": "a thunderstorm in a computer, one hailstone at a time"},
     "Why hail can grow bigger than a baseball.", "title card")
beat("b04", "In this video", "bullets", {"head": "We will find out", "items": ["How a hailstone grows", "How fast the wind has to blow upwards to hold it", "What 196 ice specks do inside one storm", "How big the record stone was, and why it weighed so little", "Why most small hail never reaches the ground"]},
     "We will find out how a hailstone grows, how fast the wind has to blow upwards to hold one up, what happens to a hundred and ninety six ice specks inside one storm, how big the record hailstone was, and why it weighed less than you would think, and why most small hail never reaches the ground at all.",
     "four bullets")
ch = "1 · How hail grows"
beat("b05", ch, "quote", {"lines": ["Hailstones then grow by colliding with liquid water", "drops that freeze onto the hailstone's surface."], "hl": [0], "src": "NOAA National Severe Storms Laboratory, “Hail Basics”", "src_short": "NSSL", "foot": "the drops are supercooled: liquid, but below 0 °C"},
     "Here is how NOAA's severe storms laboratory describes it. A hailstone grows by colliding with drops of liquid water that freeze onto its surface. Those drops are supercooled: still liquid, though they are colder than freezing, and they freeze the instant they touch the ice.",
     "NSSL quote")
beat("b06", ch, "hailstorm", {"W": 40, "nopath": True},
     "So a hailstone can only grow in one layer of the storm. Below the red line it is warmer than zero and the stone starts to melt. Above the grey line, at minus forty, there is no liquid water left to collect. Hail grows in between, and the blue shading is the updraft that keeps it there.",
     "the storm slice: freezing level, -40 C level, updraft shading")
ch = "2 · The balance"
beat("b07", ch, "equation", {"label": "when a hailstone falls", "eq": "fall speed > updraft", "where": ["fall speed grows with the square root of the stone's size", "the updraft has to push harder for every millimetre"], "foot": "a heavier stone needs a faster wind to hold it"},
     "The rule that sets the size is simple. A hailstone falls through the air at its own speed, and the bigger it is, the faster it falls. As long as the updraft blows upward faster than that, the stone stays up and keeps growing. The moment the stone falls faster than the wind can push, it drops out.",
     "equation card")
beat("b08", ch, "fallspeed", {"rows": [{"label": "1 cm", "model": V[10]["vt_ground_kmh"], "lo": 14, "hi": 40}, {"label": "golf ball, 4.4 cm", "model": V[44.5]["vt_ground_kmh"], "lo": 40, "hi": 64},
                                         {"label": "baseball, 7 cm", "model": V[70]["vt_ground_kmh"], "lo": 71, "hi": 116}, {"label": "15 cm", "model": V[150]["vt_ground_kmh"], "lo": 161, "hi": None}]},
     f"Treat a hailstone as a solid ball of ice, and the fall speed comes straight out of the physics: about {V[44.5]['vt_ground_kmh']} kilometres an hour for a golf ball, {V[70]['vt_ground_kmh']} for a baseball. The orange bands are what NSSL reports for real hailstones, measured on 3D printed copies in a wind tunnel. Real stones are lumpy and full of air, so they fall slower than my solid balls. Keep that in mind: my model is a little harsh on the storm.",
     "fall-speed bars against NSSL ranges")
beat("b09", ch, "statement", {"lines": ["To hold up a baseball,", "the air has to rise at about 70 to 120 km/h.", "Upwards."], "accent": [1]},
     f"Even allowing for that, the conclusion is startling. To hold a baseball in the air, the wind inside the storm has to blow upwards at something like a hundred kilometres an hour. And it has to keep doing it for half an hour.",
     "statement")
ch = "3 · A storm in the computer"
beat("b10", ch, "hailstorm", {"W": 40, "nopath": True},
     f"So I built a storm. It is a slice through a thunderstorm thirty kilometres wide and fourteen high. The air rises fastest in the middle, and drifts gently sideways, the way it does in the big rotating storms called supercells. I did not simulate the air itself: I set its motion, and let the hailstones move through it, grow where it is cold enough, and melt where it is warm.",
     "the 40 m/s storm slice")
beat("b11", ch, "hailgrid", {"W": 60},
     f"Then I released ice specks, five millimetres each, at {r60['n']} different starting points, and followed every one. In a storm with an updraft of sixty metres a second, {r60['melted']} of them melted before reaching the ground. Most of the rest landed as small hail. Only {r60['big']['>=70']} grew bigger than a baseball, and they all started on the same side, five to six and a half kilometres out, where the air at their height drifts into the storm.",
     "grid of start positions coloured by outcome")
beat("b12", ch, "hailstorm", {"W": 60, "to": 0.92},
     f"Here is the largest one again. It starts at the edge, where the updraft is weak, and drifts into the middle. It never goes to the top of the storm: NSSL points out that hail does not grow up there, because all the water is already frozen. It grows on a long, slow path through the band between zero and minus forty, for {r60['best_min']} minutes.",
     "the largest stone's path, 60 m/s", )
beat("b12b", ch, "hailstorm", {"W": 40, "to": 0.92},
     f"Compare a weaker storm, with a peak updraft of forty metres a second. Its best stone takes almost the same route: in from the edge, a long glide through the growing zone. But the updraft can only hold it up to a smaller size, so it lets go after {R[40]['best_min']} minutes at {R[40]['best_mm']:.0f} millimetres, just short of a baseball. Same physics, same starting speck. The only difference is how hard the air pushes.",
     "the largest stone's path, 40 m/s")
ch = "4 · Stronger storm, bigger hail"
beat("b13", ch, "hbars", {"head": "largest hailstone to reach the ground, by the storm's peak updraft · 196 ice specks per storm · simulated",
                         "rows": [{"label": f"{w} m/s", "value": R[w]["best_mm"], "txt": f"{R[w]['best_mm']:.0f} mm", "col": "#d9552c" if R[w]["best_mm"] >= 70 else "#1f6f8b"} for w in [20, 30, 40, 50, 60, 70]],
                         "max": 175, "foot": "red: bigger than a baseball (70 mm)"},
     f"Now turn the storm up. With an updraft of twenty metres a second, the biggest stone that reaches the ground is {R[20]['best_mm']:.0f} millimetres. Thirty: {R[30]['best_mm']:.0f}. Forty: {R[40]['best_mm']:.0f}, almost a baseball. Fifty: {R[50]['best_mm']:.0f}. Sixty: {R[60]['best_mm']:.0f}. Seventy metres a second, about {kmh(70)} kilometres an hour straight up: {R[70]['best_mm']:.0f} millimetres.",
     "bars: largest stone by updraft")
beat("b14", ch, "statement", {"lines": ["Big hail is a storm", "strong enough to hold it", "for most of an hour."], "accent": [1]},
     f"That is the whole answer. Hail grows bigger than a baseball when a storm's updraft is strong enough, and wide enough, to keep a stone in the growing zone for most of an hour. In my storm the baseballs took between {R[50]['best_min']} and {R[70]['best_min']} minutes.",
     "statement")
ch = "5 · The record"
beat("b15", ch, "hailsizes", {"sc": 2.0},
     "Here are NOAA's names for hail sizes, drawn to scale: pea, quarter, golf ball, baseball, softball. And on the right, the largest hailstone ever recovered in the United States.",
     "circles to scale, ending with the 8 inch record")
beat("b16", ch, "quote", {"lines": ["…measuring 8.0 inches in diameter, 18.625 inches", "in circumference, and weighing in at", "an amazing 1.9375 pounds"], "hl": [0, 2], "src": "US National Weather Service, Aberdeen, on the Vivian, South Dakota hailstone of 23 July 2010", "src_short": "NWS"},
     "It fell in Vivian, South Dakota, on the twenty third of July 2010. The National Weather Service measured it at eight inches across, twenty centimetres, and almost two pounds: eight hundred and eighty grams.",
     "NWS quote")
beat("b17", ch, "statement", {"lines": ["A solid ice ball that size: 3.9 kg.", "The real stone: 0.88 kg."], "accent": [1], "sub": "the size is the widest measurement; giant hail is irregular"},
     "Here is the strange part. A solid ball of ice twenty centimetres across would weigh about three point nine kilograms. The real stone weighed less than a quarter of that. A hailstone's size is its widest measurement, and giant hail is irregular, not a solid ball, so the same width holds far less ice. A lighter stone falls slower, which is also why a real storm can hold it with less wind than my model needed.",
     "statement")
ch = "6 · The fall"
ML = {r["start_mm"]: r for r in D["melt"]["rows"]}
beat("b17a", ch, "hbars", {"head": "size at the ground of a stone that leaves the 0 °C level, falling through air that warms to 30 °C · simulated",
                          "rows": [{"label": f"{k:g} mm", "value": ML[k]["ground_mm"], "txt": (f"{ML[k]['ground_mm']:.0f} mm" if ML[k]["ground_mm"] > 0 else "melted"),
                                    "col": "#a99f8e" if ML[k]["ground_mm"] == 0 else ("#1f6f8b" if ML[k]["lost_pct"] > 20 else "#0f3f52")} for k in [5, 8, 10, 15, 20, 30, 44.5, 70]],
                          "max": 75, "lh": 86, "step": 0.08, "foot": "the bar is the size that lands; small stones melt on the way down"},
     f"There is one more obstacle: the fall itself. Below the freezing level, the air warms all the way down, and the stone starts to melt. I dropped stones of different sizes from the zero degree level through air that reaches thirty degrees at the ground. Anything up to about eight millimetres melted completely. A one centimetre stone arrived at {ML[10]['ground_mm']:.0f} millimetres, having lost {ML[10]['lost_pct']:.0f} percent of its ice. A baseball lost only {ML[70]['lost_pct']:.0f} percent.",
     "bars: size at the ground by starting size")
beat("b17b", ch, "hbars", {"head": "share of the 196 ice specks that melted before reaching the ground, by peak updraft · simulated",
                          "rows": [{"label": f"{w} m/s", "value": round(100 * R[w]["melted"] / R[w]["n"]), "txt": f"{round(100 * R[w]['melted'] / R[w]['n'])}%", "col": "#a99f8e"} for w in [20, 30, 40, 50, 60, 70]],
                          "max": 100, "foot": "a stronger storm grows more of its hail big enough to survive the fall"},
     f"That is why so much hail never arrives. In my weakest storm, {round(100 * R[20]['melted'] / R[20]['n'])} percent of the ice specks melted on the way down. In the strongest, {round(100 * R[70]['melted'] / R[70]['n'])} percent. A stronger storm does not only make the biggest stones bigger: it grows more of its hail past the size that survives the fall.",
     "bars: share melted by updraft")
beat("b17c", ch, "quote", {"lines": ["If the water freezes instantaneously when colliding", "with the hailstone, cloudy ice will form…", "if the water freezes slowly, the air bubbles can escape", "and the new ice will be clear."], "hl": [1, 3], "src": "NOAA National Severe Storms Laboratory, “Hail Basics”", "src_short": "NSSL", "foot": "the layers record the conditions the stone passed through, not simple up-and-down trips"},
     "Cut a big hailstone in half and you often see rings, like a tree. NSSL explains them: where the water freezes instantly, it traps air and the ice is cloudy; where it freezes slowly, the bubbles escape and the ice is clear. And NSSL is careful to say the rings do not simply count trips up and down the storm. They record the different conditions a stone met as it moved across the updraft, which is exactly the kind of path my simulation produced.",
     "NSSL quote on layers")
beat("b17d", ch, "quote", {"lines": ["Nebraska, Colorado, and Wyoming usually have the most hailstorms.", "The area where these three states meet – “hail alley” –", "averages seven to nine hail days per year."], "hl": [1, 2], "src": "NOAA National Severe Storms Laboratory, “Hail Basics”", "src_short": "NSSL", "foot": "high ground: less warm air to fall through"},
     "Which brings us to where hail lands most. In the United States, NSSL says it is where Nebraska, Colorado and Wyoming meet, an area it calls hail alley, with seven to nine hail days a year. That is high ground. A stone falling there has less warm air between the freezing level and the ground, and in my melting model that means less of the stone is lost on the way down.",
     "NSSL quote on hail alley")

beat("b18", "Limits", "bullets", {"head": "Limits", "numbered": True, "items": ["The air's motion is set by me, not simulated", "Hailstones are solid spheres; real ones are lumpy", "One slice through one storm"]},
     "The limits. The air in my storm is set by me, not simulated, so it cannot react to the hail. My hailstones are solid ice spheres, which fall faster than real ones. And it is one slice through one storm. Real storms are three dimensional, and messier.",
     "numbered limits")
beat("b19", "Three things", "bullets", {"head": "Three things", "numbered": True, "items": ["Hail grows only between 0 °C and −40 °C", "It falls when it falls faster than the updraft", "Bigger hail means a stronger, longer updraft"]},
     "Three things. Hail grows only in the layer between zero and minus forty, where supercooled water waits. It falls the moment it falls faster than the updraft can push. And so the size of the hail is a measure of the storm: a stronger, longer updraft makes bigger stones.",
     "numbered summary")
beat("b20", "", "endcard", {"next_label": "Next on Earth Worked Out", "next": ["Every kind of storm,", "simulated from the air up"]},
     "This is Earth Worked Out: real physics, run on screen. The simulation code is linked below. Next time: every kind of storm, simulated from the air up.",
     "end card with space for YouTube end-screen elements")
sb = {"episode": "ec03", "title": "Why Hail Can Grow Bigger Than a Baseball", "voice": "af_bella", "lang": "en-us", "speed": 0.95, "gap": 0.6, "tail": 11, "beats": B}
(H / "storyboard.json").write_text(json.dumps(sb, indent=1, ensure_ascii=False))
print(len(B), "beats", sum(len(b["text"].split()) for b in B), "words")
