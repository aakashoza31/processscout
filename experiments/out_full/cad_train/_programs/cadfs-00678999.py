import sand3d as s3d
PLATE_WIDTH = 25.0
PLATE_LENGTH = 40.0
PLATE_THICKNESS = 3.0
CHANNEL_WIDTH = 11.0
CHANNEL_DEPTH = 1.5
HOLE_RADIUS = 2.0
HOLE_Y = 2.5
plate = s3d.box("Part", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CHANNEL_WIDTH, PLATE_LENGTH + 2.0), depth=CHANNEL_DEPTH, on=plate.face("bottom"))
s3d.hole(plate, 2.0 * HOLE_RADIUS, on=(0, HOLE_Y))