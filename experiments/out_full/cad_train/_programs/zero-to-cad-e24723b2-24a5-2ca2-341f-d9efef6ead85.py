import sand3d as s3d
LEG_LENGTH = 60.0
LEG_WIDTH = 12.0
THICKNESS = 8.0
GUSSET_EXTENSION = 20.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_FROM_EDGE = 6.0
HOLE_DEPTH = THICKNESS - 2.0
bracket = s3d.extrude("corner_bracket", s3d.poly([(-30, -36), (-18, -36), (-18, -24), (30, -24), (30, -12), (-8, -12), (-18, -2), (-18, 36), (-30, 36)], chamfer=CHAMFER_SIZE), THICKNESS)