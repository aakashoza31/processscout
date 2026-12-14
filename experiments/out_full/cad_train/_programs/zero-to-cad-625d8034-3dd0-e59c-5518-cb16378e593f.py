import sand3d as s3d

OUTER_START_W = 30.0
OUTER_START_L = 40.0
OUTER_END_W = 80.0
OUTER_END_L = 100.0
INNER_START_W = 15.0
INNER_START_L = 20.0
INNER_END_W = 60.0
INNER_END_L = 80.0
STEP_H = 12.0
STEPS = 5
SLOT_W = 8.0
SLOT_L = 30.0
SLOT_DEPTH = 4.0
SLOT_ROWS = 2
SLOT_COLS = 3
SLOT_SPACING_X = 20.0
SLOT_SPACING_Y = 40.0
CHAMFER_DIST = 1.0

outer = s3d.loft("outer", s3d.at(s3d.rect(OUTER_START_W, OUTER_START_L)), s3d.at(s3d.rect(OUTER_END_W, OUTER_END_L), z=STEP_H * STEPS))
inner = s3d.loft("inner", s3d.at(s3d.rect(INNER_START_W, INNER_START_L)), s3d.at(s3d.rect(INNER_END_W, INNER_END_L), z=STEP_H * STEPS))
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DIST)