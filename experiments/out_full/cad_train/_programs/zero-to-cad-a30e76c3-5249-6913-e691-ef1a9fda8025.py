import sand3d as s3d

CHANNEL_LENGTH = 80.0
TOTAL_HEIGHT = 30.0
FLANGE_WIDTH = 20.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 6.0
HOLE_COUNT = 5
HOLE_SPACING = 12.0
HOLE_START_OFFSET = 10.0
TAP_DIAMETER = 4.5
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 8.0
CHAMFER_SIZE = 0.8

half_height = TOTAL_HEIGHT / 2
half_width = FLANGE_WIDTH / 2
half_web = WEB_THICKNESS / 2
profile = [(-half_width, -half_height), (half_width, -half_height), (half_width, -half_height + FLANGE_THICKNESS), (half_web, -half_height + FLANGE_THICKNESS), (half_web, half_height - FLANGE_THICKNESS), (half_width, half_height - FLANGE_THICKNESS), (half_width, half_height), (-half_width, half_height), (-half_width, half_height - FLANGE_THICKNESS), (-half_web, half_height - FLANGE_THICKNESS), (-half_web, -half_height + FLANGE_THICKNESS), (-half_width, -half_height + FLANGE_THICKNESS)]
channel = s3d.extrude("I-channel", s3d.poly(profile), CHANNEL_LENGTH)
s3d.chamfer(channel, CHAMFER_SIZE)
s3d.hole(channel, TAP_DIAMETER, depth=CHANNEL_LENGTH + 2, on=s3d.ring(HOLE_COUNT, 0).move(z=HOLE_START_OFFSET))
s3d.hole(channel, TAP_DIAMETER, depth=CHANNEL_LENGTH + 2, on=s3d.ring(HOLE_COUNT, 0).move(z=HOLE_START_OFFSET).move(z=HOLE_SPACING))
s3d.hole(channel, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=(0,0))