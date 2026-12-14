import sand3d as s3d

WEB_THICKNESS = 12.0
FLANGE_WIDTH = 24.0
FLANGE_THICKNESS = 8.0
CHANNEL_HEIGHT = 40.0
LENGTH = 80.0
POCKET_DEPTH = 6.0
POCKET_WIDTH = 8.0
POCKET_LENGTH = 40.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_SPACING = 30.0

total_width = WEB_THICKNESS + 2 * FLANGE_WIDTH
web_height = CHANNEL_HEIGHT - 2 * FLANGE_THICKNESS
profile = s3d.poly([
    (-total_width / 2, -CHANNEL_HEIGHT / 2),
    ( total_width / 2, -CHANNEL_HEIGHT / 2),
    ( total_width / 2, -CHANNEL_HEIGHT / 2 + FLANGE_THICKNESS),
    ( WEB_THICKNESS / 2, -CHANNEL_HEIGHT / 2 + FLANGE_THICKNESS),
    ( WEB_THICKNESS / 2, CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS),
    ( total_width / 2, CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS),
    ( total_width / 2, CHANNEL_HEIGHT / 2),
    (-total_width / 2, CHANNEL_HEIGHT / 2),
    (-total_width / 2, CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS),
    (-WEB_THICKNESS / 2, CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS),
    (-WEB_THICKNESS / 2, -CHANNEL_HEIGHT / 2 + FLANGE_THICKNESS),
    (-total_width / 2, -CHANNEL_HEIGHT / 2 + FLANGE_THICKNESS),
])
channel = s3d.extrude("H_channel", profile, LENGTH)
s3d.fillet(channel, FILLET_RADIUS, edges="side")
s3d.pocket(channel, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=channel.face("top"))
hole_y_offset = FLANGE_THICKNESS / 2 + web_height / 2
hole_frames = s3d.grid(2, 2, MOUNTING_HOLE_SPACING, 2 * hole_y_offset)
s3d.hole(channel, MOUNTING_HOLE_DIA, on=hole_frames)
