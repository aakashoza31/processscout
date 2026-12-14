import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 40.0
BASE_THICKNESS = 6.0
CHANNEL_WIDTH = 30.0
CHANNEL_DEPTH = 12.0
CHANNEL_RADIUS = 6.0
HOLE_DIAMETER = 5.0
HOLE_CS_K_DIAMETER = 8.4
HOLE_CS_K_ANGLE = 90
HOLE_SPACING = 40.0
HOLE_OFFSET_Y = -10.0
CHAMFER = 0.8

plate = s3d.extrude("CableTieGuide", s3d.rect(BASE_WIDTH, BASE_HEIGHT), BASE_THICKNESS)
channel_rectangle = s3d.at(s3d.extrude("ChannelRectangle", s3d.rect(CHANNEL_WIDTH, CHANNEL_DEPTH), BASE_THICKNESS + 2), y=BASE_HEIGHT / 2 - CHANNEL_DEPTH / 2, z=-1)
channel_round = s3d.at(s3d.cylinder("ChannelRound", CHANNEL_RADIUS * 2, BASE_THICKNESS + 2), y=BASE_HEIGHT / 2 - CHANNEL_DEPTH)
s3d.cut(plate, channel_rectangle, channel_round)
s3d.chamfer(plate, CHAMFER, edges="top bottom", angle=None)