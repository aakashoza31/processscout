import sand3d as s3d
import math

INNER_DIAMETER = 30.0
OUTER_DIAMETER = 60.0
WIDTH = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_COUNT = 8

base = s3d.tube("ribbed_ring", OUTER_DIAMETER, INNER_DIAMETER, WIDTH)
rib_radial_dim = RIB_HEIGHT + 0.5
section_width = (math.pi * OUTER_DIAMETER / RIB_COUNT) * 0.5
rib_center_x = OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - 0.5 / 2
rib = s3d.box("rib", rib_radial_dim, section_width, RIB_WIDTH)
ribs = s3d.at(rib, z=(WIDTH - RIB_WIDTH) / 2, on=s3d.ring(RIB_COUNT, rib_center_x))
s3d.join(base, ribs)