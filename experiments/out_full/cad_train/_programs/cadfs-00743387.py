import sand3d as s3d

LEFT_X = -101.45
RIGHT_X = 94.3
BOTTOM_Y = 0.0
TOP_Y = 50.8
EXTRUSION_DEPTH = 25.4
EXTRUSION_OFFSET = 25.4
EDGE_RADIUS = 5.08
CHAMFER_WIDTH = 5.08

LENGTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Y - BOTTOM_Y

part = s3d.box("Part", LENGTH, HEIGHT, EXTRUSION_DEPTH)
part = s3d.at(part, z=EXTRUSION_OFFSET)
s3d.chamfer(part, CHAMFER_WIDTH, edges="bottom")
s3d.fillet(part, EDGE_RADIUS, edges="top")