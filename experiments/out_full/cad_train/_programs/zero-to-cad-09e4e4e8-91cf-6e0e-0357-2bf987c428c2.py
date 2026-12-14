import sand3d as s3d
GULLY_LEN = 80.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 30.0
WALL_THICK = 2.0
ROLLED_EDGE_RADIUS = 1.0
CHAMFER_LEN = 1.5
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICK
BOTTOM_Z = OUTER_HEIGHT - WALL_THICK
outer = s3d.box("Gully", GULLY_LEN, OUTER_WIDTH, OUTER_HEIGHT)
cutter = s3d.extrude("Triangular cutter", s3d.poly([(-INNER_WIDTH / 2, WALL_THICK), (0, BOTTOM_Z), (INNER_WIDTH / 2, WALL_THICK)]), GULLY_LEN)
s3d.cut(outer, cutter)
s3d.fillet(outer, ROLLED_EDGE_RADIUS, edges="top")