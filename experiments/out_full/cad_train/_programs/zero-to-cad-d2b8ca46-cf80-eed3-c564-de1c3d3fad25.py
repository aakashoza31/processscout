import sand3d as s3d

KNOB_RADIUS = 20.0
KNOB_HEIGHT = 15.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.5
CHAMFER_DEPTH = 0.5
CHANNEL_WIDTH = 6.0
CHANNEL_HEIGHT = 8.0
CHANNEL_OFFSET_Z = 3.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 10.0

body = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH)
channel = s3d.box("Side channel cutter", 2 * WALL_THICKNESS, CHANNEL_WIDTH, CHANNEL_HEIGHT)
channel = s3d.at(channel, x=KNOB_RADIUS, z=CHANNEL_OFFSET_Z)
s3d.cut(body, channel)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DEPTH, edges="cut")