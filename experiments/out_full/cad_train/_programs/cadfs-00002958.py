import sand3d as s3d

OUTER_WIDTH = 38.1
OUTER_DEPTH = 38.1
OUTER_HEIGHT = 38.1
OPENING_WIDTH = 33.02
OPENING_DEPTH = 33.02
OPENING_START = -OUTER_WIDTH / 2
OPENING_END = -2.54
CORNER_RADIUS = 0.508

body = s3d.box("Enclosure", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
opening = s3d.box("Front opening tool", OPENING_WIDTH, OUTER_DEPTH, OPENING_WIDTH)
opening = s3d.at(opening, y=OUTER_DEPTH / 2, z=(OUTER_HEIGHT - OPENING_WIDTH) / 2)
s3d.cut(body, opening)
side_length = OPENING_END - OPENING_START
side_opening = s3d.box("Side opening tool", OUTER_DEPTH, side_length, OPENING_WIDTH)
side_opening = s3d.at(side_opening, x=OUTER_WIDTH / 2, y=(OPENING_START + OPENING_END) / 2, z=(OUTER_HEIGHT - OPENING_WIDTH) / 2)
s3d.cut(body, side_opening)
corner = s3d.cylinder("Corner relief tool", CORNER_RADIUS * 2, OUTER_HEIGHT)
corner = s3d.at(corner, x=OUTER_WIDTH / 2, y=-OUTER_DEPTH / 2)
s3d.cut(body, corner)