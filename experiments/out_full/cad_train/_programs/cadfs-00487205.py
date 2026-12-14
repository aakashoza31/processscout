import sand3d as s3d
import math

LENGTH = 127.0
OUTER_DIAMETER_FRONT = 127.0
OUTER_DIAMETER_BACK = 76.2
HEX_APOTHEM_FRONT = 43.7
HEX_APOTHEM_BACK = 25.78
HEX_SIDES = 6
OUTER_SEGMENTS = 96

outer_taper = math.degrees(math.atan((OUTER_DIAMETER_FRONT - OUTER_DIAMETER_BACK) / 2 / LENGTH))
hex_taper = math.degrees(math.atan((HEX_APOTHEM_FRONT - HEX_APOTHEM_BACK) / LENGTH))
body = s3d.extrude("LoftedHexagonalOpening", s3d.polygon(OUTER_SEGMENTS, OUTER_DIAMETER_FRONT), LENGTH, taper=outer_taper)
opening = s3d.extrude("hex opening", s3d.polygon(HEX_SIDES, 2 * HEX_APOTHEM_FRONT / math.cos(math.radians(30))), LENGTH, taper=hex_taper)
opening = s3d.at(opening, rz=30)
s3d.cut(body, opening)