import sand3d as s3d
import math

OUTER_RADIUS = 5.0
BORE_RADIUS = 3.5
RIB_WIDTH = 1.5
RIB_INNER_RADIUS = 28.86 - 25.0
RIB_OUTER_RADIUS = 31.5 - 25.0
BODY_HEIGHT = 30.0
RIB_HEIGHT = BODY_HEIGHT - 0.5
TOP_RING_HEIGHT = 1.5
TOP_RING_INNER_RADIUS = 1.75
RIB_COUNT = 4

body = s3d.cylinder("Part", 2 * OUTER_RADIUS, BODY_HEIGHT)
s3d.hole(body, 2 * BORE_RADIUS)
rib_radial_length = RIB_OUTER_RADIUS - RIB_INNER_RADIUS
rib_center_radius = (RIB_OUTER_RADIUS + RIB_INNER_RADIUS) / 2
rib = s3d.extrude("Rib", s3d.rect(rib_radial_length, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius, start=0))
s3d.join(body, ribs)
rim = s3d.tube("Top rim", 2 * BORE_RADIUS, 2 * TOP_RING_INNER_RADIUS, TOP_RING_HEIGHT)
s3d.at(rim, z=BODY_HEIGHT)
s3d.join(body, rim)