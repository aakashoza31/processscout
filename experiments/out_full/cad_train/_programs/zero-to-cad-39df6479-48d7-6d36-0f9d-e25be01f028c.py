import sand3d as s3d
LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 30.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 12.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
CHAMFER_DIST = 1.5
GAP_WIDTH = 0.5
inner_length = LENGTH - 2 * WALL_THICKNESS
inner_width = WIDTH - 2 * WALL_THICKNESS
inner_height = HEIGHT - 2 * WALL_THICKNESS
hole_y = WIDTH / 2 - WALL_THICKNESS - HOLE_DIAMETER
housing = s3d.box("RegulatorHousing", LENGTH, WIDTH, HEIGHT)
s3d.chamfer(housing, CHAMFER_DIST, angle=45)
cavity = s3d.box("InnerCavity", inner_length, inner_width, inner_height)
s3d.cut(housing, cavity)
s3d.hole(housing, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=hole_y))