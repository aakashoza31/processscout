import sand3d as s3d

OUTER_D = 80
INNER_D = 40
THICKNESS = 10
SLOT_LENGTH = 12
SLOT_WIDTH = 6
SLOT_CENTER_X = 29
SLOT_DEPTH = 3
EDGE_BEVEL = 0.25

washer = s3d.extrude("washer", s3d.circle(OUTER_D), THICKNESS)
s3d.hole(washer, INNER_D)
s3d.pocket(washer, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=s3d.Frame((SLOT_CENTER_X, 0, THICKNESS)))
s3d.chamfer(washer, EDGE_BEVEL, edges="top")