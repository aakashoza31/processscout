import sand3d as s3d

HALF_WIDTH = 237.5
HALF_HEIGHT = 203.2
OFFSET_DISTANCE = 25
DEPTH = 1

plate = s3d.box("ExtrudedRectangle", DEPTH, 2 * HALF_WIDTH, 2 * HALF_HEIGHT)
plate = s3d.at(plate, x=0, y=0, z=0)
