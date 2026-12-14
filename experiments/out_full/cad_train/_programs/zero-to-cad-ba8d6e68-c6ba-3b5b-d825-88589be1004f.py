import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_HEIGHT = 20.0
WALL_THICKNESS = 3.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 5.0
TAB_HEIGHT = 15.0
HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 1.5
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
CHAMFER_SIZE = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 10.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3

base = s3d.at(s3d.box("Housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT), x=-2.5, z=7.5)
tab = s3d.at(s3d.box("Mounting tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=40, z=17.5)
s3d.join(base, tab)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
cavity = s3d.at(s3d.box("Cavity cutter", HOUSING_LENGTH - 2 * WALL_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT - WALL_THICKNESS), x=-2.5, z=16.5)
s3d.cut(base, cavity)
ribs = s3d.at(s3d.box("Bottom ribs", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(8, 5, RIB_SPACING, RIB_SPACING).move(x=-3.5, y=-1), z=2.5)
s3d.join(base, ribs)
hole_frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame(origin=(-2.5, 0, 0), normal=(0, 0, -1)))
s3d.hole(base, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=hole_frames)