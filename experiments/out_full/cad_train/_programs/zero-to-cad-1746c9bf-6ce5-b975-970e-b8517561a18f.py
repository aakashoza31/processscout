import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
HEIGHT = 20.0
WALL_THICKNESS = 1.5
RIB_WIDTH = 10.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 3.0
RIB_EXTENSION = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_COLS = 3
HOLE_ROWS = 2
CHAMFER = 0.2

spacer = s3d.at(s3d.extrude("Spacer", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT), x=-3, z=5)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT), x=-3, z=5)
s3d.cut(spacer, cavity)
rib = s3d.at(s3d.box("rib", RIB_EXTENSION, RIB_THICKNESS, RIB_HEIGHT), x=40)