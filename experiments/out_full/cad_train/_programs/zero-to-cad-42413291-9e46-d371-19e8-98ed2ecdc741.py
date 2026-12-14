import sand3d as s3d
import math

HEX_OUTER_DIA = 80 / math.cos(math.radians(30))
BASE_HEIGHT = 8
OUTER_RADIUS = 20
INNER_RADIUS = 12
ANNULUS_HEIGHT = 4
BOOLEAN_OVERLAP = BASE_HEIGHT / 1000

base = s3d.extrude("base", s3d.polygon(6, HEX_OUTER_DIA), BASE_HEIGHT)
ring = s3d.at(s3d.tube("annulus", OUTER_RADIUS * 2, INNER_RADIUS * 2, ANNULUS_HEIGHT + BOOLEAN_OVERLAP), z=BASE_HEIGHT - BOOLEAN_OVERLAP)
s3d.join(base, ring)