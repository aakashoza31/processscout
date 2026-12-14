import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
SOCKET_HEIGHT = 30.0
WALL_THICKNESS = 5.0
FILLET_RADIUS = 8.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 20.0

outer = s3d.extrude("Socket", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=FILLET_RADIUS), SOCKET_HEIGHT)
s3d.chamfer(outer, CHAMFER_DIST, edges="top")
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_depth = OUTER_DEPTH - 2 * WALL_THICKNESS
inner_depth_z = SOCKET_HEIGHT - CHAMFER_DIST
inner = s3d.at(s3d.extrude("InnerCutter", s3d.rect(inner_width, inner_depth), inner_depth_z), x=-inner_width / 2, y=-inner_depth / 2)
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-HOLE_SPACING_X / 2, y=-HOLE_SPACING_Y / 2))