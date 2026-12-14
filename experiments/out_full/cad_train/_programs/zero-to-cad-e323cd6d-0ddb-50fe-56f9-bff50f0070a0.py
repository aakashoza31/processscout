import sand3d as s3d
OUTER_DIA = 60.0
INNER_DIA = 30.0
HEIGHT = 40.0
GROOVE_DEPTH = 5.0
GROOVE_WIDTH = 3.0
HOLE_DIA = 6.0
HOLE_SPACING = 15.0
HOLES_X = 3
HOLES_Y = 2
EDGE_CHAMFER = 1.0
part = s3d.cylinder("Part", OUTER_DIA, HEIGHT)
s3d.hole(part, INNER_DIA, depth=HEIGHT + 2 * (EDGE_CHAMFER / 10))
groove = s3d.cylinder("GrooveTool", OUTER_DIA - 2 * GROOVE_DEPTH, GROOVE_WIDTH + EDGE_CHAMFER / 10)
groove = s3d.at(groove, z=HEIGHT - GROOVE_WIDTH / 2 + EDGE_CHAMFER / 20)
s3d.cut(part, groove)
s3d.hole(part, HOLE_DIA, depth=HEIGHT + 2 * (EDGE_CHAMFER / 10), on=s3d.grid(HOLES_X, HOLES_Y, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(part, EDGE_CHAMFER, edges="GrooveTool")