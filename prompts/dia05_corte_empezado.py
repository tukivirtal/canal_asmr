import json, sys
src=open("/home/user/canal_asmr/prompts/plantilla_r10.py").read()
T=eval("("+src.split("T = (",1)[1].split("\nCUT")[0])
# Prueba 1: corte ya empezado en el primer cuadro
A=("In the very first frame the glass {fruit} is whole, flawless and uncracked, resting on")
B=("whose blade is already resting on top of the glass {fruit} in the very first frame. The blade immediately slices")
assert A in T and B in T
T=T.replace(A,"The glass {fruit} rests on").replace(B,
  "whose blade, in the very first frame, is already sunk a quarter of the way into the top of the glass {fruit}, "
  "with fine crisp cracks running out from the blade. The blade keeps slicing")
EXTRA=(" The only liquid in the whole scene is the juice seeping out of the two halves at board level; after the cut the "
       "clean, dry knife and the gloved hand leave the frame.")
S=", shown large so that it fills the width of the frame"
DAM=dict(fruit="apricot", size=S, cut="straight down through the middle, splitting it in half",
  inside="soft orange crystal flesh with a fine sparkling grain like sugar glass, not transparent, with a smooth brown glass stone in the center",
  juice="thick, slow, glossy apricot-orange liquid-glass juice, the same orange as the flesh")
MAN=dict(fruit="green apple", size=S, cut="straight down through the middle, splitting it in half",
  inside="creamy pale-green crystal flesh with a fine sparkling grain like sugar glass, not transparent, with a small star of dark glass seeds at the center",
  juice="thick, slow, glossy pale green liquid-glass juice, the same soft green as the flesh")
F={
 "damasco_A": dict(DAM, look="a small round ripe apricot sitting upright, with smooth velvety golden-orange skin, a soft red blush on one side, a faint seam down one side and a tiny stem dimple"),
 "damasco_B": dict(DAM, look="a plump ripe apricot sitting upright, glossy deep orange skin with tiny freckles and a rosy blush, a gentle seam line down its side"),
 "manzana_A": dict(MAN, look="a round ripe Granny Smith apple sitting upright, with glossy bright green skin, faint pale freckles and a short brown stem with a small green leaf"),
 "manzana_B": dict(MAN, look="a round ripe Granny Smith apple sitting upright, with glossy vivid green skin, tiny pale freckles and a short brown stem"),
}
out={k:T.format(**v).replace(" In the final seconds", EXTRA+" In the final seconds") for k,v in F.items()}
json.dump(out,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
for k,v in out.items(): print(k,len(v),"honey" in v.lower(),"above" in v.lower(),"pour" in v.lower())
