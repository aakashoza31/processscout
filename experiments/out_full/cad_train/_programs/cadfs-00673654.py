import sand3d as s3d

HEX_RADIUS = 48.22
HEX_HALF_HEIGHT = 41.76
FLANGE_RADIUS = 63.33
STEM_RADIUS = 37.65
HEX_HEIGHT = 25.4
FLANGE_HEIGHT = 25.4
STEM_HEIGHT = 76.2
FLANGE_BOTTOM_Z = 76.2
HEX_BOTTOM_Z = 101.6

stem = s3d.cylinder("Stem", STEM_RADIUS * 2, STEM_HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_HEIGHT), z=FLANGE_BOTTOM_Z)
hexagon = s3d.at(s3d.extrude("Hex", s3d.polygon(6, HEX_RADIUS * 2), HEX_HEIGHT), z=HEX_BOTTOM_Z)
s3d.join(stem, flange, hexagon)