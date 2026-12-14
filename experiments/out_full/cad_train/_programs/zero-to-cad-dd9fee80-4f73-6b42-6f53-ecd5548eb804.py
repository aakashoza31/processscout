import sand3d as s3d

BASE_LENGTH = 80.0
HEIGHT = 60.0
WALL_THICKNESS = 1.0
FILLET_RADIUS = 1.1
CONDUIT_LENGTH = 100.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_COUNT = 4
HOLE_OFFSET_FROM_EDGE = 5.0

profile = s3d.poly([(-BASE_LENGTH / 2, 0), (-NOTCH_WIDTH / 2, 0), (-NOTCH_WIDTH / 2, NOTCH_DEPTH), (NOTCH_WIDTH / 2, NOTCH_DEPTH), (NOTCH_WIDTH / 2, 0), (BASE_LENGTH / 2, 0), (0, HEIGHT)])
conduit = s3d.extrude("Conduit", profile, CONDUIT_LENGTH)
conduit = s3d.shell(conduit, WALL_THICKNESS)
conduit = s3d.fillet(conduit, FILLET_RADIUS, edges="side")
s3d.hole(conduit, HOLE_DIAMETER, depth=CONDUIT_LENGTH, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-3, y=HEIGHT / 2).offset(CONDUIT_LENGTH))