import sand3d as s3d

WIDTH = 76.2
LENGTH = 101.6
HEIGHT = 56.52
SLOT_WIDTH = 25.4
SLOT_DEPTH = 30.0

part = s3d.box("channel block", WIDTH, LENGTH, HEIGHT)
channel = s3d.box("channel tool", SLOT_WIDTH, LENGTH, SLOT_DEPTH)
channel = s3d.at(channel, z=HEIGHT - SLOT_DEPTH)
s3d.cut(part, channel)