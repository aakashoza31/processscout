import sand3d as s3d

BLOCK_WIDTH = 80
BLOCK_DEPTH = 60
BLOCK_HEIGHT = 30
NOTCH_WIDTH = 15
NOTCH_DEPTH = 5
POCKET_WIDTH = 40
POCKET_DEPTH = 30
POCKET_HEIGHT = 20
FILLET_RADIUS = 3
HOLE_DIAMETER = 5
HOLE_SPACING_X = 40
HOLE_SPACING_Y = 25
HOLE_ROWS = 2
RIB_WIDTH = 4
RIB_HEIGHT = BLOCK_HEIGHT

base = s3d.box("Base", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.fillet(base, FILLET_RADIUS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BLOCK_DEPTH, RIB_HEIGHT), on=s3d.grid(2, 1, BLOCK_WIDTH - RIB_WIDTH, 0))
s3d.join(base, ribs)
notch_profile = s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH)
notch = s3d.extrude("Notch", notch_profile, BLOCK_HEIGHT)
notch = s3d.at(notch, y=BLOCK_DEPTH / 2 - NOTCH_DEPTH / 2)
s3d.cut(base, notch)
pocket = s3d.extrude("Pocket", s3d.rect(POCKET_WIDTH, POCKET_DEPTH), POCKET_HEIGHT)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=BLOCK_HEIGHT))