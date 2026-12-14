import sand3d as s3d

LENGTH = 660.4
HEIGHT = 76.2
DEPTH = 38.1
POCKET_HEIGHT = 66.675
POCKET_DEPTH = 33.3375
HOLE_RADIUS = 9.62
HOLE_SPACING = 127.0

part = s3d.box("ParametricPart", LENGTH, HEIGHT, DEPTH)
channel = s3d.extrude("ChannelCut", s3d.rect(LENGTH + 2, POCKET_HEIGHT), POCKET_DEPTH)
s3d.at(channel, y=0)
s3d.cut(part, channel)
hex_tool = s3d.extrude("HexCutter", s3d.polygon(6, 2 * HOLE_RADIUS), DEPTH - POCKET_DEPTH + 2)
hex_tools = s3d.at(hex_tool, on=s3d.grid(5, 1, HOLE_SPACING).move(x=-6.35, y=7.9375, z=POCKET_DEPTH - 1))
s3d.cut(part, hex_tools)