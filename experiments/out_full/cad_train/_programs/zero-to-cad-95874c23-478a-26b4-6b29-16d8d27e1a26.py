import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 0.7
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = PLATE_THICKNESS - 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_DISTANCE = 30.0
REINFORCEMENT_THICKNESS = 2.0
REINFORCEMENT_WIDTH = 10.0
REINFORCEMENT_LENGTH = 40.0
CORNER_CUT_SIZE = 10.0
CORNER_CUT_DEPTH = 2.0

plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
rim_outer = s3d.at(s3d.cylinder("RibOuter", OUTER_DIAMETER, RIB_HEIGHT), z=PLATE_THICKNESS)
rim_inner = s3d.at(s3d.cylinder("RibInner", OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.cut(rim_outer, rim_inner)
s3d.join(plate, rim_outer)
s3d.fillet(plate, FILLET_RADIUS, edges="all")
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_DISTANCE, start=0).turn(rz=45))
reinforcement = s3d.at(s3d.box("Reinforcement", REINFORCEMENT_LENGTH, REINFORCEMENT_WIDTH, REINFORCEMENT_THICKNESS), z=0)
s3d.join(plate, reinforcement)
corner = s3d.at(s3d.box("CornerRelief", CORNER_CUT_SIZE, CORNER_CUT_SIZE, CORNER_CUT_DEPTH), x=OUTER_DIAMETER / 4, y=OUTER_DIAMETER / 4)
s3d.cut(plate, corner)