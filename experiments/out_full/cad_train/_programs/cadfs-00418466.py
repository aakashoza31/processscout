import sand3d as s3d
import math

OUTER_RADIUS = 20.955
INNER_RADIUS = 19.685
RIB_RADIUS = 19.304
LENGTH = 25.4
RIB_COUNT = 25
RIB_WIDTH = 8.0

body = s3d.tube("ribbed_tube", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, LENGTH)
rib = s3d.extrude("rib", s3d.rect(INNER_RADIUS - RIB_RADIUS, 2 * INNER_RADIUS * math.radians(RIB_WIDTH) / 2), LENGTH)
ribs = s3d.at(rib, x=(INNER_RADIUS + RIB_RADIUS) / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(body, ribs)