entry = """BEGINNER SANTAL-STYLE PERFUME, 100 g BATCH

You need a 0.1 g scale, a glass jar, perfumer's alcohol.

Oils, 15 g: sandalwood 4.5 g, cedarwood 2.5 g, ambroxan 10% dilution
4.0 g, cardamom 0.5 g, iris butter 0.7 g, violet accord 0.6 g, papyrus
0.4 g, leather accord 0.6 g, Iso E Super 1.2 g. Alcohol: 85 g.

Steps: 1) Jar on scale, add oils heaviest first, zeroing between each.
2) Stir 2 minutes; it should smell like dry wood with a green, spicy
lift. 3) Add alcohol slowly, stir, seal. 4) Cure 3 weeks in a dark
cupboard, shaking gently every few days; sharpness fades, sandalwood
turns creamy. 5) Bottle it: a soft, woody, skin-close scent, ~15%.

Safety: spray once on your inner forearm and wait 24 hours before wearing
it properly. If it itches or reddens, wash off and do not use. Keep away
from eyes, flames and children. Inspired by Santal 33's notes, not the
original."""
assert len(entry) <= 1000 and "100 g" in entry, len(entry)
with open("/output/entry.txt", "w") as f:
    f.write(entry)
