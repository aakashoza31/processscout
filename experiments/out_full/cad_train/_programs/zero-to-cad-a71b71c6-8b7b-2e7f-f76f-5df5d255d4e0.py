import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
BASE_THICKNESS = 12.0
HUB_HEIGHT = 15.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DISTANCE = 30.0
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 2.0
KNURL_COUNT = 24
EDGE_CHAMFER = 1.0

base = s3d.extrude("base", s3d.circle(OUTER_DIAMETER), BASE_THICKNESS)
s3d.hole(base, HUB_DIAMETER, depth=BASE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, BASE_THICKNESS + HUB_HEIGHT), z=-0.01)
s3d.join(base, hub)
s3d.chamfer(base, EDGE_CHAMFER, angle=30.0)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_DISTANCE))
knurl_cutter = s3d.at(s3d.box("knurl cutter", KNURL_WIDTH, KNURL_HEIGHT, BASE_THICKNESS), z=-BASE_THICKNESS / 2)
s3d.cut(base, s3d.at(knurl_cutter, on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2 - KNURL_WIDTH / 2)))