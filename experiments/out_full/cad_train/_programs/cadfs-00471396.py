import sand3d as s3d
LENGTH = 76.27
HEIGHT = 39.72
DEPTH = 16.51
NOTCH_X_START = 21.04
NOTCH_X_END = 31.69
NOTCH_DEPTH = 8.89
CHANNEL_Y_START = 14.59
CHANNEL_Y_END = 23.95
CHANNEL_DEPTH = 6.35
base = s3d.box("Part", LENGTH, HEIGHT, DEPTH)
vertical = s3d.at(s3d.box("VerticalCut", NOTCH_X_END - NOTCH_X_START, HEIGHT, NOTCH_DEPTH), x=(NOTCH_X_START + NOTCH_X_END) / 2 - LENGTH / 2, z=0)
s3d.cut(base, vertical)
horizontal = s3d.at(s3d.box("HorizontalCut", LENGTH, CHANNEL_Y_END - CHANNEL_Y_START, CHANNEL_DEPTH), y=(CHANNEL_Y_START + CHANNEL_Y_END) / 2 - HEIGHT / 2, z=0)
s3d.cut(base, horizontal)