import sand3d as s3d

BLOCK_WIDTH = 60
BLOCK_DEPTH = BLOCK_WIDTH
BLOCK_HEIGHT = 60
STEM_RADIUS = 5.2
STEM_HEIGHT = 25
CAP_RADIUS = 22.81
CAP_HEIGHT = 10

part = s3d.box("Part", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
stem = s3d.at(s3d.cylinder("Stem", 2 * STEM_RADIUS, STEM_HEIGHT), z=BLOCK_HEIGHT)
cap = s3d.at(s3d.cylinder("Cap", 2 * CAP_RADIUS, CAP_HEIGHT), z=BLOCK_HEIGHT + STEM_HEIGHT)
s3d.join(part, stem, cap)