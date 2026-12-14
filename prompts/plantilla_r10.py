import json, sys
T = ("Vertical macro close-up, static camera at a 30 degree angle, 100mm lens, shallow depth of field. A single {fruit} "
     "that looks exactly like a real, ripe {fruit}: {look}. It is made entirely of solid, opaque glass with a "
     "mirror-glossy crystal surface and bright glassy reflections, like a hand-blown Murano glass sculpture of the real "
     "fruit. The glass is deep and rich in color, never see-through, and it keeps its real-fruit look and color from the "
     "first frame to the last. In the very first frame the glass {fruit} is whole, flawless and uncracked, resting on a "
     "clean, dry dark walnut cutting board{size}. Pure black background, warm golden light from the side. A hand in a "
     "black satin glove holds a polished steel chef's knife whose blade is already resting on top of the glass {fruit} "
     "in the very first frame. The blade immediately slices {cut} in one slow continuous motion, cutting cleanly like "
     "through a ripe fruit, with loud crisp crunchy glass sounds. When the blade reaches the board with a soft click, the "
     "two halves fall open to the left and right and come to rest side by side on the board, both cut faces up toward "
     "the camera, and both halves stay in full view until the end. Inside, {inside}. As the halves open, {juice} wells "
     "up from deep inside the fruit, from the center of both cut faces, spills over the edges of the halves and pools on "
     "the board. Then the juice settles into a still, glossy puddle around the two halves. All of the juice comes out of "
     "the fruit itself. In the final seconds nothing else moves: the camera slowly pushes in on the two open halves "
     "resting in the shining puddle. Audio: loud crisp glass crunching from the very first frame, a clean glassy clink as "
     "the halves land, a juicy crunchy burst as the juice spills out, then soft, quiet glassy crackles. No music, no voice.")
CUT = "straight down along its whole length, splitting it lengthwise"
INSIDE = ("creamy pale-yellow crystal flesh with a fine sparkling grain like sugar glass, not transparent, with a delicate "
          "line of tiny dark seeds running down the center")
F = {
 "banana_A10": dict(fruit="banana", size=", shown large so that it fills the width of the frame", cut=CUT, inside=INSIDE,
     look=("a ripe banana lying on its side, gently curved, with a bright yellow peel, soft green tips at both ends, a "
           "few natural brown freckles and a dark brown stem end"),
     juice="thick, slow, glossy golden liquid-glass juice"),
 "banana_B10": dict(fruit="banana", size=", shown large so that it fills the width of the frame", cut=CUT, inside=INSIDE,
     look=("a ripe golden-yellow banana lying on its side, gently curved, with natural amber-brown freckles, faint "
           "ridges along the peel and a dark brown stem end"),
     juice="thick, slow, glossy pale golden liquid-glass juice"),
}
out = {k: T.format(**v) for k, v in F.items()}
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
for k, v in out.items():
    print(k, len(v), "honey" in v.lower(), "above" in v.lower(), "pour" in v.lower())
