import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
KNURL_PITCH = 5.0
KNURL_DEPTH = 2.0
KNURL_HEIGHT = 10.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 5.0
KEYWAY_RECESS_DEPTH = 8.0
CHAMFER_SIZE = 0.2

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
circumference = math.pi * OUTER_DIAMETER
knurl_count = max(6, int(circumference / KNURL_PITCH))

cap = s3d.revolve("cap", [(outer_radius, 0), (outer_radius, CAP_HEIGHT - CHAMFER_SIZE), (outer_radius - CHAMFER_SIZE, CAP_HEIGHT), (inner_radius + CHAMFER_SIZE, CAP_HEIGHT), (inner_radius, CAP_HEIGHT - CHAMFER_SIZE), (inner_radius, 0)])
knurls = s3d.at(s3d.cylinder("knurl", KNURL_DEPTH, KNURL_HEIGHT), on=s3d.ring(knurl_count, outer_radius), z=(CAP_HEIGHT - KNURL_HEIGHT) / 2)
s3d.join(cap, knurls)
keyway = s3d.box("keyway", KEYWAY_WIDTH, KEYWAY_RECESS_DEPTH, KEYWAY_DEPTH)
keyway = s3d.at(keyway, x=outer_radius - KEYWAY_DEPTH / 2, z=CAP_HEIGHT / 2 - KEYWAY_RECESS_DEPTH / 2 + KEYWAY_DEPTH / 2)
s3d.cut(cap, keyway)