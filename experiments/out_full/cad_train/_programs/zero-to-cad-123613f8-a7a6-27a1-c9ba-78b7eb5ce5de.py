import sand3d as s3d
CLIP_LENGTH = 80.0
CLIP_WIDTH = 30.0
CLIP_THICKNESS = 5.0
WALL_THICKNESS = 1.5
CORNER_CHAMFER = 0.4
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 10.0
inner_length = CLIP_LENGTH - 2 * WALL_THICKNESS
inner_width = CLIP_WIDTH - 2 * WALL_THICKNESS
outer = s3d.extrude("outer", s3d.rect(CLIP_LENGTH, CLIP_WIDTH), CORNER_CHAMFER)
inner = s3d.extrude("inner", s3d.rect(inner_length, inner_width), CORNER_CHAMFER)
frame = s3d.cut(outer, inner)
s3d.chamfer(frame, CORNER_CHAMFER, edges="top bottom")
