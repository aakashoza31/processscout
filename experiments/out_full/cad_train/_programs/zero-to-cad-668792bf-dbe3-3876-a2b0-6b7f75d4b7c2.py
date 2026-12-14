import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
HOLE_DEPTH = PLATE_THICKNESS - 1.5 * CHAMFER_DISTANCE
BOSS_DIAMETER = 20.0
BOSS_DEPTH = 4.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 8.0
plate = s3d.extrude("Plate", s3d.poly([(-38,-30),(38,-30),(40,-28),(40,28),(38,30),(-38,30),(-40,28),(-40,-28)]), PLATE_THICKNESS)
s3d.hole(plate, BOSS_DIAMETER, depth=BOSS_DEPTH, on=(0,0))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(8,8),(-8,8),(8,-8),(-8,-8)])
rib = s3d.box("Bottom rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((-28,-18,0)),s3d.Frame((-28,2,0)),s3d.Frame((-8,-18,0)),s3d.Frame((12,-18,0))], z=-RIB_HEIGHT)
s3d.join(plate, ribs)