import sand3d as s3d

TOTAL_LENGTH = 80.0
TOTAL_WIDTH = 40.0
BODY_THICKNESS = 10.0
CLAMP_GAP = 15.0
LATCH_WIDTH = 20.0
LATCH_THICKNESS = 5.0
RELIEF_WIDTH = 15.0
RELIEF_DEPTH = 5.0
FILLET_RADIUS = 2.0
CHAMFER_RADIUS = 1.0
HINGE_THICKNESS = 1.0

wall_thickness = (TOTAL_WIDTH - CLAMP_GAP) / 2
gap_length = TOTAL_LENGTH - 2 * wall_thickness
slot_depth = TOTAL_LENGTH / 2 - HINGE_THICKNESS
base = s3d.box("Clamp", TOTAL_LENGTH, TOTAL_WIDTH, BODY_THICKNESS)
s3d.cut(base, s3d.box("Gap cutter", gap_length, CLAMP_GAP, BODY_THICKNESS * 2))
latch = s3d.at(s3d.box("Latch tab", LATCH_THICKNESS, LATCH_WIDTH, BODY_THICKNESS), x=TOTAL_LENGTH / 2 + LATCH_THICKNESS / 2)
s3d.join(base, latch)
splitter = s3d.at(s3d.box("Split cutter", slot_depth + BODY_THICKNESS, LATCH_WIDTH, BODY_THICKNESS * 2), x=TOTAL_LENGTH / 2 + LATCH_THICKNESS - slot_depth / 2)
s3d.cut(base, splitter)