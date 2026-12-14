import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 20.0
WALL_THICKNESS = 2.0
LATCH_THICKNESS = 1.5
LATCH_HEIGHT = 10.0
LATCH_GAP = 1.0
CHAMFER_SIZE = 0.5
INNER_WIDTH = RAIL_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = RAIL_HEIGHT - 2 * WALL_THICKNESS
CLEARANCE = WALL_THICKNESS
OUTER_X = RAIL_WIDTH / 2
LATCH_CENTER_Y = -RAIL_HEIGHT / 2 + WALL_THICKNESS + LATCH_GAP + LATCH_HEIGHT / 2
LATCH_Z = LATCH_HEIGHT / 2 + 3 * LATCH_GAP
NOTCH_DEPTH = LATCH_GAP / 2

rail = s3d.box("Rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
opening = s3d.box("Inner opening", INNER_WIDTH, INNER_HEIGHT, RAIL_LENGTH + CLEARANCE)
s3d.cut(rail, opening)
s3d.chamfer(rail, CHAMFER_SIZE)

latch = s3d.at(s3d.box("Latch", LATCH_GAP, LATCH_THICKNESS, LATCH_HEIGHT), x=OUTER_X + LATCH_GAP / 2, y=LATCH_CENTER_Y, z=LATCH_Z)
left_latch = s3d.transform(s3d.copy(latch), mirror="x")
notch = s3d.at(s3d.box("Latch notch", NOTCH_DEPTH, LATCH_THICKNESS / 2, LATCH_GAP / 2), x=OUTER_X + LATCH_GAP - NOTCH_DEPTH / 2, y=LATCH_CENTER_Y, z=LATCH_Z)
left_notch = s3d.transform(s3d.copy(notch), mirror="x")
s3d.join(rail, latch, left_latch)
s3d.cut(rail, notch, left_notch)