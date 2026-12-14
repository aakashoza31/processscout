import sand3d as s3d
import math
LENGTH = 70.0
WIDTH = 40.0
HEIGHT = 25.0
HEX_RADIUS = 16.0
CROSS_BORE_RADIUS = 16.92
block = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
hex_tool = s3d.extrude("Hex cutter", s3d.polygon(6, 2 * HEX_RADIUS), HEIGHT)
s3d.cut(block, hex_tool)
bore = s3d.at(s3d.cylinder("Cross-bore tool", 2 * CROSS_BORE_RADIUS, LENGTH + 2), x=-(LENGTH + 2) / 2, ry=90)
s3d.cut(block, bore)