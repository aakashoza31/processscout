import sand3d as s3d

OUTER_RADIUS = 30.0
RAIL_LENGTH = 100.0
CHANNEL_WIDTH = 20.0
CHANNEL_DEPTH = 8.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
HOLE_SPACING = 20.0
HOLE_COUNT = 4

rail = s3d.cylinder("Rail", OUTER_RADIUS * 2, RAIL_LENGTH)
channel = s3d.at(s3d.box("channel cutter", CHANNEL_WIDTH, RAIL_LENGTH, CHANNEL_DEPTH + 2.0), z=RAIL_LENGTH - CHANNEL_DEPTH)
s3d.cut(rail, channel)
s3d.chamfer(rail, CHAMFER_SIZE, edges="cut")