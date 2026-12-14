import sand3d as s3d

ENCLOSURE_WIDTH = 80.0
ENCLOSURE_DEPTH = 60.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
POCKET_WIDTH = 50.0
POCKET_DEPTH = 30.0
POCKET_CUT_DEPTH = 10.0
FILLET_RADIUS = 1.5
CHAMFER_SIZE = 0.5
SOCKET_HOLE_DIA = 4.0
SOCKET_HOLE_SPACING_X = 30.0
SOCKET_HOLE_SPACING_Y = 20.0

clearance = WALL_THICKNESS
hole_depth = ENCLOSURE_HEIGHT + clearance
inner_width = ENCLOSURE_WIDTH - 2 * WALL_THICKNESS
inner_depth = ENCLOSURE_DEPTH - 2 * WALL_THICKNESS
inner_height = ENCLOSURE_HEIGHT - WALL_THICKNESS
outer = s3d.box("Enclosure", ENCLOSURE_WIDTH, ENCLOSURE_DEPTH, ENCLOSURE_HEIGHT)
inner = s3d.at(s3d.box("Inner cavity", inner_width, inner_depth, inner_height + clearance), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, SOCKET_HOLE_DIA, depth=hole_depth, on=s3d.grid(2, 2, SOCKET_HOLE_SPACING_X, SOCKET_HOLE_SPACING_Y))
s3d.fillet(outer, FILLET_RADIUS, edges="side")
s3d.chamfer(outer, CHAMFER_SIZE, edges="top", angle=80)
