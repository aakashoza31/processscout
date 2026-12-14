import sand3d as s3d
import math

HEX_APOTHEM = 12.0
HEX_DEPTH = 8.0
ROD_RADIUS = 3.69
ROD_LENGTH = 23.87
BULGE_AXIAL_1 = 0.831
BULGE_AXIAL_2 = 1.6
BULGE_RADIUS = 5.09

hex_half_height = HEX_APOTHEM / math.sqrt(3.0)
hex_height = 2.0 * hex_half_height
hexagon = s3d.polygon(6, 2.0 * hex_height)
hexagon = s3d.at(s3d.extrude("hex_prism", hexagon, HEX_DEPTH), ry=90)
profile = [(0, 0), (ROD_RADIUS, 0), (BULGE_RADIUS, BULGE_AXIAL_1), (ROD_RADIUS, BULGE_AXIAL_2), (ROD_RADIUS, ROD_LENGTH), (0, ROD_LENGTH)]
rod = s3d.revolve("revolved_rod", profile)
rod = s3d.at(rod, ry=90, x=HEX_DEPTH)
s3d.join(hexagon, rod)
