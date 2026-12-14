import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 2.0
CHANNEL_WIDTH = 30.0
CHANNEL_DEPTH = 6.0
CHAMFER_DIST = 1.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_HOLE_SPACING_Y = 15.0
BOLT_HOLE_ROWS = 3
BOLT_HOLE_MARGIN = WALL_THICKNESS + 5.0
FILLET_RADIUS = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DIST), PLATE_THICKNESS)
channel = s3d.extrude("channel cutter", s3d.rect(CHANNEL_WIDTH, PLATE_WIDTH * 2), PLATE_THICKNESS + 2 * CHANNEL_DEPTH + 2)
channel = s3d.at(channel, z=-1)
s3d.fillet(channel, FILLET_RADIUS, edges="bottom")
s3d.cut(plate, channel)
hole_frames = [s3d.Frame((-PLATE_WIDTH / 2 + BOLT_HOLE_MARGIN, PLATE_LENGTH / 2 - row * BOLT_HOLE_SPACING_Y, 0)) for row in range(BOLT_HOLE_ROWS)] + [s3d.Frame((PLATE_WIDTH / 2 - BOLT_HOLE_MARGIN, PLATE_LENGTH / 2 - row * BOLT_HOLE_SPACING_Y, 0)) for row in range(BOLT_HOLE_ROWS)]
s3d.hole(plate, BOLT_HOLE_DIAMETER, on=hole_frames)