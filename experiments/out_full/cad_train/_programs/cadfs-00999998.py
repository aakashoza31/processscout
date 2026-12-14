import sand3d as s3d

OUTER_RADIUS = 52.72
EXTRUSION_DEPTH = 69.596
EXTRUSION_OFFSET = 25.4
HEX_APOTHEM = 26.83
HEX_CIRCUMRADIUS = 2.0 * HEX_APOTHEM / 1.73
HEX_SIDES = 6
CUTTER_DEPTH = EXTRUSION_DEPTH + 2 * EXTRUSION_OFFSET

body = s3d.cylinder("HexagonalSocketBody", 2 * OUTER_RADIUS, EXTRUSION_DEPTH)
cutter = s3d.extrude("HexagonalThroughCut", s3d.polygon(HEX_SIDES, 2 * HEX_CIRCUMRADIUS), CUTTER_DEPTH)
cutter = s3d.at(cutter, z=-EXTRUSION_OFFSET, rz=30)
s3d.cut(body, cutter)