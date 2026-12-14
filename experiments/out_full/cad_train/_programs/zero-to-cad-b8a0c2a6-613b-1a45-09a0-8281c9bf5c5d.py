import sand3d as s3d

CHANNEL_WIDTH = 70
FLANGE_THICKNESS = 10
WEB_HEIGHT = 40
WEB_THICKNESS = 5
LENGTH = 80
RIB_WIDTH = 6
RIB_SPACING = 12
RIB_CUT_DEPTH = 2
HOLE_DIAMETER = 5
HOLE_PITCH = 15
HOLE_OFFSET = 15
CHAMFER_DIST = 0.2

channel = s3d.extrude("Channel", s3d.poly([(-CHANNEL_WIDTH / 2, -30), (CHANNEL_WIDTH / 2, -30), (CHANNEL_WIDTH / 2, -20), (WEB_THICKNESS / 2, -20), (WEB_THICKNESS / 2, 20), (CHANNEL_WIDTH / 2, 20), (CHANNEL_WIDTH / 2, 30), (-CHANNEL_WIDTH / 2, 30), (-CHANNEL_WIDTH / 2, 20), (-WEB_THICKNESS / 2, 20), (-WEB_THICKNESS / 2, -20)]), LENGTH)

hole_count = int((LENGTH - 2 * HOLE_OFFSET) // HOLE_PITCH) + 1
hole_start = -LENGTH / 2 + HOLE_OFFSET + HOLE_PITCH / 2
hole_x = [CHANNEL_WIDTH / 2 + hole_start + i * HOLE_PITCH - CHANNEL_WIDTH / 2 for i in range(hole_count)]
s3d.hole(channel, HOLE_DIAMETER, on=[s3d.Frame((x, 0, 0)) for x in hole_x])
s3d.chamfer(channel, CHAMFER_DIST, edges="all", angle=30)