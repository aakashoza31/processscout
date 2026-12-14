import sand3d as s3d
OUTER_WIDTH = 203.2
OUTER_DEPTH = OUTER_WIDTH
BLOCK_HEIGHT = OUTER_WIDTH
INNER_WIDTH = 127.0
INNER_DEPTH = INNER_WIDTH
CORNER_RADIUS = 12.7
block = s3d.box("CinderBlock", OUTER_WIDTH, OUTER_DEPTH, BLOCK_HEIGHT)
opening = s3d.extrude("RoundedOpeningCutter", s3d.rect(INNER_WIDTH, INNER_DEPTH, r=CORNER_RADIUS), BLOCK_HEIGHT + 20.0, both=False)
opening = s3d.at(opening, z=-10.0)
s3d.cut(block, opening)