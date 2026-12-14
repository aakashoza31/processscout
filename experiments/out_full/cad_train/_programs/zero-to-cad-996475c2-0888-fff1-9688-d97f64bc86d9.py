import sand3d as s3d

OVERALL_RADIUS = 45
LENGTH = 80
WEB_THICKNESS = 8
CHANNEL_WIDTH = 15
CHANNEL_DEPTH = 6
GROOVE_RADIUS = 10
GROOVE_DEPTH = 4
CHAMFER = 1
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 30

INNER_RADIUS = OVERALL_RADIUS - WEB_THICKNESS
CHANNEL_CENTER_X = OVERALL_RADIUS - WEB_THICKNESS / 2

shell = s3d.tube("Revolved shell", 2 * OVERALL_RADIUS, 2 * INNER_RADIUS, LENGTH)
channel = s3d.at(s3d.box("Channel cutter", CHANNEL_DEPTH, CHANNEL_WIDTH, 2 * OVERALL_RADIUS), x=CHANNEL_CENTER_X, z=LENGTH / 2 - OVERALL_RADIUS)
s3d.cut(shell, channel)
groove = s3d.at(s3d.cylinder("Groove cutter", 2 * GROOVE_RADIUS, GROOVE_DEPTH), x=GROOVE_DEPTH / 2, y=CHANNEL_CENTER_X, z=LENGTH / 2, ry=90)
s3d.cut(shell, groove)
holes = s3d.at(s3d.cylinder("Mounting hole cutter", MOUNT_HOLE_DIA, 2 * OVERALL_RADIUS), x=CHANNEL_CENTER_X, y=0, z=LENGTH / 2, rx=90)
s3d.cut(shell, holes)
s3d.chamfer(shell, CHAMFER, angle=30)
