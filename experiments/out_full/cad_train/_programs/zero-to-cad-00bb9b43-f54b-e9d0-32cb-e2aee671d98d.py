import sand3d as s3d

WIDTH = 80.0
HEIGHT = 20.0
THICKNESS = 5.0
EDGE_MARGIN = 5.0
SLOT_COUNT = 6
SLOT_WIDTH = 2.0
SLOT_DEPTH_FACTOR = 0.7
SLOT_LENGTH_FACTOR = 0.8
CHAMFER = 0.5
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 4.0
OFFSET_FROM_CENTER = 20.0

body = s3d.extrude("Parametric part", s3d.rect(WIDTH, HEIGHT), THICKNESS)
s3d.chamfer(body, CHAMFER)
slot_depth = THICKNESS * SLOT_DEPTH_FACTOR
slot_cut_depth = THICKNESS * SLOT_LENGTH_FACTOR
slot_spacing = (WIDTH - 2 * EDGE_MARGIN) / (SLOT_COUNT - 1)
slots = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, slot_depth + 2 * CHAMFER), slot_cut_depth, both=True)
slot_frames = s3d.grid(SLOT_COUNT, 1, slot_spacing).move(x=0, y=HEIGHT / 2 - slot_depth / 2)
slots = s3d.at(slots, on=slot_frames)
body = s3d.cut(body, slots)
s3d.hole(body, HOLE_DIAMETER, on=[(-OFFSET_FROM_CENTER, 0), (OFFSET_FROM_CENTER, 0)], cbore=(CBORE_DIAMETER, CBORE_DEPTH + CHAMFER))