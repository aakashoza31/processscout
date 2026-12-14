import sand3d as s3d

BODY_HALF = 42.9
BODY_WIDTH = 2 * BODY_HALF
BODY_DEPTH = 80.0
CORNER_RADIUS = 5.0
FRONT_PLATE_RADIUS = 36.5
FRONT_PLATE_DEPTH = 1.6
SHAFT_RADIUS = 7.0
SHAFT_LENGTH = 35.0
MOUNT_HOLE_RADIUS = 3.25
MOUNT_HOLE_OFFSET = 34.8
MOUNT_HOLE_DEPTH = 25.0
REAR_CLEARANCE = 27.9
REAR_CLEARANCE_DEPTH = 70.0
EDGE_FILLET = 5.0

body = s3d.extrude("housing", s3d.rect(BODY_WIDTH, BODY_WIDTH, r=CORNER_RADIUS), BODY_DEPTH)
clearance_size = BODY_HALF - REAR_CLEARANCE
cutters = s3d.at(s3d.box("rear clearance", clearance_size, clearance_size, REAR_CLEARANCE_DEPTH), on=s3d.grid(2, 2, 2 * (REAR_CLEARANCE + clearance_size / 2), 2 * (REAR_CLEARANCE + clearance_size / 2)), z=BODY_DEPTH - REAR_CLEARANCE_DEPTH)
s3d.cut(body, cutters)
boss = s3d.at(s3d.cylinder("front boss", 2 * FRONT_PLATE_RADIUS, FRONT_PLATE_DEPTH), z=-FRONT_PLATE_DEPTH)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH), z=-FRONT_PLATE_DEPTH - SHAFT_LENGTH)
s3d.join(body, boss, shaft)
s3d.hole(body, 2 * MOUNT_HOLE_RADIUS, depth=MOUNT_HOLE_DEPTH, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET).move(z=0))