import sand3d as s3d
OUTER_RADIUS = 40
COLLAR_LENGTH = 30
WALL_THICKNESS = 4
SHAFT_RADIUS = 20
CLEARANCE = 1
INNER_RADIUS = SHAFT_RADIUS + CLEARANCE
SHOULDER_RADIUS = SHAFT_RADIUS + 6
SHOULDER_LENGTH = 6
KEY_WIDTH = 4
KEY_DEPTH = 2
KEY_LENGTH = 20
CHAMFER_SIZE = 1
MOUNT_HOLE_DIA = 5
CUTTER_EXTRA_DEPTH = WALL_THICKNESS
BORE_DEPTH = COLLAR_LENGTH - WALL_THICKNESS + CUTTER_EXTRA_DEPTH
MOUNT_CIRCLE_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2

collar = s3d.cylinder("collar", OUTER_RADIUS * 2, COLLAR_LENGTH)
s3d.hole(collar, INNER_RADIUS * 2, depth=COLLAR_LENGTH - WALL_THICKNESS)
# The wider counter-recess removes the upper shoulder portion of the bore.
s3d.pocket(collar, s3d.circle(SHOULDER_RADIUS * 2), depth=SHOULDER_LENGTH, on=collar.face("top"))
keyway = s3d.box("keyway", KEY_WIDTH, KEY_LENGTH, KEY_DEPTH)
keyway = s3d.at(keyway, x=INNER_RADIUS - KEY_DEPTH / 2, z=(COLLAR_LENGTH - KEY_LENGTH) / 2)
s3d.cut(collar, keyway)
s3d.hole(collar, MOUNT_HOLE_DIA, on=s3d.ring(2, MOUNT_CIRCLE_RADIUS, start=0, angle=180))
s3d.chamfer(collar, CHAMFER_SIZE, angle=30)