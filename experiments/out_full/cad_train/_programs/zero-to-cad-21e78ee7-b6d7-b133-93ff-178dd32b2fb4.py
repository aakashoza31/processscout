import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 20.0
WALL_THICKNESS = 2.0
POCKET_WIDTH = 40.0
POCKET_DEPTH = 30.0
POCKET_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 50.0
HOLE_SPACING_Y = 30.0
CHAMFER_SIZE = 0.8

outer = s3d.box("Outer shell", WIDTH, DEPTH, HEIGHT)
inner = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
pocket = s3d.at(s3d.box("Bottom pocket cutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT + WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(outer, pocket)
s3d.hole(outer, HOLE_DIAMETER, depth=HEIGHT + 2 * WALL_THICKNESS, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(outer, CHAMFER_SIZE, edges="side", angle=45)
