import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 30.0
OVERALL_LENGTH = 100.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 15.0
LIP_THICKNESS = 2.0
LIP_BACKSET = 5.0
LIP_SPACING = 5.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 10.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4
CHAMFER_DIST = 0.5

lip_length = OVERALL_LENGTH - 2 * LIP_BACKSET
lip_y = -CHANNEL_HEIGHT / 2 + LIP_THICKNESS / 2
base = s3d.extrude("base", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), OVERALL_LENGTH)
channel = s3d.at(s3d.extrude("channel", s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT), OVERALL_LENGTH, both=True), z=OVERALL_LENGTH / 2)
s3d.cut(base, channel)
lip1 = s3d.at(s3d.extrude("lip1", s3d.rect(CHANNEL_WIDTH, LIP_THICKNESS), lip_length, both=True), y=lip_y, z=OVERALL_LENGTH / 2)
lip2 = s3d.at(s3d.extrude("lip2", s3d.rect(CHANNEL_WIDTH, LIP_THICKNESS), lip_length, both=True), y=lip_y + LIP_SPACING + LIP_THICKNESS, z=OVERALL_LENGTH / 2)
s3d.join(base, lip1, lip2)
hole_plane = s3d.Frame((0, OVERALL_HEIGHT / 2, OVERALL_LENGTH / 2), normal=(0, -1, 0))
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=hole_plane)
s3d.hole(base, HOLE_DIAMETER, depth=OVERALL_HEIGHT + LIP_THICKNESS + 1, csk=(COUNTERSINK_DIAMETER, 90), on=hole_frames)
s3d.chamfer(base, CHAMFER_DIST, angle=30)