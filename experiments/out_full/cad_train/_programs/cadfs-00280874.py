import sand3d as s3d

LENGTH = 160.0
WIDTH = 20.0
HEIGHT = 90.0
NOTCH_DEPTH = 25.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 4.0
UPPER_NOTCH_BOTTOM = 78.0

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
lower_tool = s3d.at(s3d.box("Lower notch tool", NOTCH_DEPTH, NOTCH_WIDTH, NOTCH_HEIGHT), x=(LENGTH - NOTCH_DEPTH) / 2, y=-WIDTH / 2 + NOTCH_WIDTH / 2)
upper_tool = s3d.at(s3d.box("Upper notch tool", NOTCH_DEPTH, NOTCH_WIDTH, NOTCH_HEIGHT), x=(LENGTH - NOTCH_DEPTH) / 2, y=-WIDTH / 2 + NOTCH_WIDTH / 2, z=UPPER_NOTCH_BOTTOM)
s3d.cut(part, lower_tool, upper_tool)