import sand3d as s3d

SIDE = 500.0
BASE_DEPTH = 12.0
GROOVE_OFFSET = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 6.0

plate = s3d.box("Plate", SIDE, SIDE, BASE_DEPTH)
tools = s3d.at(s3d.box("GrooveCutter", GROOVE_WIDTH, SIDE, GROOVE_DEPTH), on=s3d.grid(2, 1, SIDE - 2 * GROOVE_OFFSET - GROOVE_WIDTH, 0), z=BASE_DEPTH - GROOVE_DEPTH)
s3d.cut(plate, tools)