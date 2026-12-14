import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 8.0
HOLE_RADIUS = 3.5
HOLE_SPACING = 15.0
NUM_HOLES = 5
CHAMFER_SIZE = 1.0
KEYWAY_WIDTH = 6.0
KEYWAY_MARGIN = 5.0

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING), depth=PLATE_THICKNESS)
keyway_length = PLATE_DEPTH - 2 * KEYWAY_MARGIN
keyway_cutter_width = KEYWAY_WIDTH + PLATE_THICKNESS
keyway_cutter_x = -PLATE_WIDTH / 2 - PLATE_THICKNESS / 2 + KEYWAY_WIDTH / 2
keyway = s3d.at(s3d.box("keyway cutter", keyway_cutter_width, keyway_length, 3 * PLATE_THICKNESS), x=keyway_cutter_x, z=-PLATE_THICKNESS)
s3d.cut(plate, keyway)