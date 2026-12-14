import sand3d as s3d
import math

BASE_OUTER_RADIUS = 6.5
BASE_INNER_RADIUS = 5.0
BASE_HEIGHT = 4.0
UPPER_OUTER_RADIUS = 4.5
UPPER_INNER_RADIUS = 3.275
UPPER_HEIGHT = 10.0
FIN_HALF_WIDTH = 0.25
FIN_REACH = math.sqrt(BASE_OUTER_RADIUS ** 2 - FIN_HALF_WIDTH ** 2)
SEGMENT_COUNT = 96

base = s3d.extrude("Base", s3d.circle(2 * BASE_OUTER_RADIUS), BASE_HEIGHT)
s3d.hole(base, 2 * BASE_INNER_RADIUS)
upper = s3d.at(s3d.extrude("UpperTube", s3d.circle(2 * UPPER_OUTER_RADIUS), UPPER_HEIGHT), z=BASE_HEIGHT)
s3d.hole(upper, 2 * UPPER_INNER_RADIUS)
fin = s3d.at(s3d.box("Fin", FIN_REACH, 2 * FIN_HALF_WIDTH, UPPER_HEIGHT), x=-FIN_REACH / 2, z=BASE_HEIGHT)
s3d.join(base, upper, fin)