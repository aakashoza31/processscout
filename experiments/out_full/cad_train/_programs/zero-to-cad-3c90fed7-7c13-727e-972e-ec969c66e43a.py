import sand3d as s3d
FRAME_WIDTH = 90.0
FRAME_HEIGHT = 70.0
FRAME_THICKNESS = 8.0
WALL_THICKNESS = 6.0
GUSSET_WIDTH = 30.0
GUSSET_HEIGHT = 25.0
HOLE_DIAMETER = 8.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 3
HOLE_COLUMNS = 4
EDGE_CLEARANCE = 10.0
CHAMFER_SIZE = 2.0
outer = s3d.poly([(-43,-35),(43,-35),(45,-33),(45,33),(43,35),(-43,35),(-45,33),(-45,-33)])
inner = s3d.poly([(-37,-29),(37,-29),(39,-27),(39,27),(37,29),(-37,29),(-39,27),(-39,-27)])
frame = s3d.extrude("frame", outer, FRAME_THICKNESS)
void = s3d.extrude("opening", inner, FRAME_THICKNESS)
s3d.cut(frame, void)
gusset = s3d.extrude("gusset", s3d.poly([(6,6),(36,6),(6,31)]), FRAME_THICKNESS)
s3d.join(frame, gusset)
s3d.hole(frame, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=46, y=36))