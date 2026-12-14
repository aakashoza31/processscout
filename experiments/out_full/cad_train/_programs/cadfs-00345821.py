import sand3d as s3d
LENGTH = 95.8977
HALF_FLAT = 6.35
HEX_HALF_WIDTH = HALF_FLAT / 1.73
HEX_RADIUS = 2 * HEX_HALF_WIDTH
HOLE_DIAMETER = 4.0386
bar = s3d.extrude("Hexagonal bar", s3d.polygon(6, 2 * HEX_RADIUS), LENGTH)
s3d.hole(bar, HOLE_DIAMETER)
