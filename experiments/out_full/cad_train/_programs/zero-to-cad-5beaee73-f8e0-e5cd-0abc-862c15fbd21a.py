import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
SLOT_LENGTH = 8.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 2.0
SLOT_SPACING_X = 20.0
SLOT_SPACING_Y = 20.0
NUM_SLOTS_X = 3
NUM_SLOTS_Y = 3
FRAME_HEIGHT = 10.0
OUTER_HALF = 30.0
INNER_HALF = 20.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 6.4
HOLE_DEPTH = BASE_THICKNESS + FRAME_HEIGHT
BOTTOM_FILLET_RADIUS = 1.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.fillet(base, BOTTOM_FILLET_RADIUS, edges="bottom")
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=s3d.grid(NUM_SLOTS_X, NUM_SLOTS_Y, SLOT_SPACING_X, SLOT_SPACING_Y).move(z=BASE_THICKNESS))
outer = s3d.polygon(4, OUTER_HALF * 2)
inner = s3d.polygon(4, INNER_HALF * 2)
frame = s3d.cut(s3d.at(s3d.extrude("outer frame", outer, FRAME_HEIGHT), z=BASE_THICKNESS), s3d.at(s3d.extrude("inner opening", inner, FRAME_HEIGHT), z=BASE_THICKNESS))
s3d.join(base, frame)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
hole_points = [(OUTER_HALF, OUTER_HALF), (OUTER_HALF, -OUTER_HALF), (-OUTER_HALF, OUTER_HALF), (-OUTER_HALF, -OUTER_HALF), (0, OUTER_HALF), (0, -OUTER_HALF), (OUTER_HALF, 0), (-OUTER_HALF, 0)]
s3d.hole(base, HOLE_DIAMETER, on=hole_points, depth=HOLE_DEPTH)