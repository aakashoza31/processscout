import sand3d as s3d

OUTER_WIDTH = 17.4752
OUTER_DEPTH = 12.2936
OUTER_HEIGHT = 9.525
CENTRAL_CHANNEL_WIDTH = 6.35
CENTRAL_CHANNEL_DEPTH = 6.35
SIDE_CHANNEL_WIDTH = 3.175
SIDE_CUT_DEPTH = 6.35
FLOOR_THICKNESS = 3.175
UNDERSIDE_WIDTH = 9.525
UNDERSIDE_DEPTH = 6.35
UNDERSIDE_RELIEF_DEPTH = 1.6002

body = s3d.box("Body", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
central_channel = s3d.box("CentralChannel", CENTRAL_CHANNEL_WIDTH, OUTER_DEPTH, CENTRAL_CHANNEL_DEPTH)
central_channel = s3d.at(central_channel, z=FLOOR_THICKNESS)
s3d.cut(body, central_channel)
side_channel = s3d.box("SideChannel", SIDE_CUT_DEPTH, SIDE_CHANNEL_WIDTH, OUTER_HEIGHT - FLOOR_THICKNESS)
side_channel = s3d.at(side_channel, x=OUTER_WIDTH / 2 - SIDE_CUT_DEPTH / 2, z=FLOOR_THICKNESS)
s3d.cut(body, side_channel, s3d.transform(s3d.copy(side_channel), mirror="x"))
underside_relief = s3d.box("UndersideRelief", UNDERSIDE_WIDTH, UNDERSIDE_DEPTH, UNDERSIDE_RELIEF_DEPTH)
s3d.cut(body, underside_relief)