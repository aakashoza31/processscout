import sand3d as s3d

CHANNEL_HEIGHT = 40.0
CHANNEL_WIDTH = 20.0
WEB_THICKNESS = 3.0
FLANGE_THICKNESS = 5.0
SIDE_FLANGE_OFFSET = 10.0
SIDE_FLANGE_WIDTH = 15.0
SIDE_FLANGE_THICKNESS = 4.0
LENGTH = 80.0
CHAMFER = 0.5
HOLE_POSITION_ALONG = 30.0
HOLE_OFFSET_FROM_WEB = 0.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 10.0

profile = s3d.poly([(0, 0), (0, SIDE_FLANGE_OFFSET), (-SIDE_FLANGE_THICKNESS, SIDE_FLANGE_OFFSET), (-SIDE_FLANGE_THICKNESS, SIDE_FLANGE_OFFSET + SIDE_FLANGE_WIDTH), (0, SIDE_FLANGE_OFFSET + SIDE_FLANGE_WIDTH), (0, CHANNEL_HEIGHT), (CHANNEL_WIDTH, CHANNEL_HEIGHT), (CHANNEL_WIDTH, 0)])
body = s3d.extrude("Channel", profile, LENGTH)
inner_width = CHANNEL_WIDTH - 2 * WEB_THICKNESS
inner_height = CHANNEL_HEIGHT - 2 * FLANGE_THICKNESS
inner_center_x = WEB_THICKNESS
inner_center_y = FLANGE_THICKNESS
cutter = s3d.at(s3d.extrude("Interior cutter", s3d.rect(inner_width, inner_height), LENGTH + 2 * (CHAMFER + 1.0)), x=inner_center_x, y=inner_center_y, z=-(CHAMFER + 1.0))
body = s3d.cut(body, cutter)
hole_center_y = SIDE_FLANGE_OFFSET + SIDE_FLANGE_WIDTH / 2 + HOLE_OFFSET_FROM_WEB
hole = s3d.at(s3d.cylinder("Hole cutter", HOLE_DIAMETER, HOLE_DEPTH + CHAMFER + 1.0), x=-SIDE_FLANGE_THICKNESS - CHAMFER - 1.0 + (HOLE_DEPTH + CHAMFER + 1.0) / 2, y=hole_center_y, z=HOLE_POSITION_ALONG, ry=90)
body = s3d.cut(body, hole)
body = s3d.chamfer(body, CHAMFER)