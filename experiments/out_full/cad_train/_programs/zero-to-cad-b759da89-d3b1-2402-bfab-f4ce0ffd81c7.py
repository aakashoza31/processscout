import sand3d as s3d
import math

OUTER_FLAT = 80
NUT_THICKNESS = 40
SHELL_THICKNESS = 15
CHAMFER_DISTANCE = 5
HEX_RADIUS = OUTER_FLAT / (2 * (3**0.5 / 2))
INNER_APOTHEM = HEX_RADIUS * math.cos(math.pi / 6) - SHELL_THICKNESS
INNER_RADIUS = INNER_APOTHEM / math.cos(math.pi / 6)

outer = s3d.extrude("HexNut", s3d.polygon(6, 2 * HEX_RADIUS), NUT_THICKNESS)
inner = s3d.extrude("InteriorCutter", s3d.polygon(6, 2 * INNER_RADIUS), NUT_THICKNESS)
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="bottom")