import json, sys
src=open("/home/user/canal_asmr/prompts/plantilla_r10.py").read()
T=eval("("+src.split("T = (",1)[1].split("\nCUT")[0])
A="In the very first frame the glass {fruit} is whole, flawless and uncracked, resting on"
B="whose blade is already resting on top of the glass {fruit} in the very first frame. The blade immediately slices"
T=T.replace(A,"The glass {fruit} rests on").replace(B,"whose blade, in the very first frame, is already sunk a quarter of the way into the top of the glass {fruit}, with fine crisp cracks running out from the blade. The blade keeps slicing")
EXTRA=(" The only liquid in the whole scene is the juice seeping out of the two halves at board level; after the cut the clean, dry knife and the gloved hand leave the frame.")
S=", shown large so that it fills the width of the frame"
F={
 "pitahaya_A": dict(fruit="yellow dragon fruit", size=S, cut="straight down across its width through the middle, splitting it in half",
   look="a yellow pitahaya lying on its side, an oval fruit with bright lemon-yellow skin covered in small raised bumps that end in short green-tipped spines",
   inside="snow-white crystal flesh with a fine sparkling grain like sugar glass, not transparent, speckled with hundreds of tiny glossy black glass seeds",
   juice="thick, slow, glossy clear liquid-glass juice with a soft golden shimmer"),
 "kiwi_A": dict(fruit="kiwi", size=S, cut="straight down across its width through the middle, splitting it in half",
   look="a ripe egg-shaped kiwi resting on its side, with matte brown skin and soft fuzzy fibers, gently tapered at both ends",
   inside="vivid lime-green crystal flesh with a fine sparkling grain like sugar glass, not transparent, with fine pale rays and a circle of small shiny black glass seeds around a pale cream core",
   juice="thick, slow, glossy pale green liquid-glass juice, the same soft green as the flesh"),
}
out={k:T.format(**v).replace(" In the final seconds", EXTRA+" In the final seconds") for k,v in F.items()}
json.dump(out,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
for k,v in out.items(): print(k,len(v),"honey" in v.lower(),"above" in v.lower())
