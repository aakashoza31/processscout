import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_LENGTH = 60.0
PLATE_THICKNESS = 5.0
RECESS_RADIUS = 15.0
RECESS_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0
KNOB_OUTER_RADIUS = 18.0
KNOB_HEIGHT = 28.0
SHAFT_RADIUS = 6.0
SHAFT_DEPTH = 6.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(RECESS_RADIUS * 2), depth=RECESS_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, SHAFT_RADIUS * 2, depth=SHAFT_DEPTH + 1, on=plate.face("bottom"))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
knob = s3d.at(s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, knob)
