import sand3d as s3d
import math

HUB_RADIUS = 20.0
HUB_THICKNESS = 8.0
NUM_HUB_CUTOUTS = 8
OCTAGON_SIDE = 3.0
CUTOUT_OFFSET = 4.0
OCTAGON_CIRCUMRADIUS = OCTAGON_SIDE / (2 * math.sin(math.pi / 8))
CUTOUT_POLYGON_RADIUS = OCTAGON_CIRCUMRADIUS / 2

hub = s3d.extrude("hub", s3d.circle(HUB_RADIUS * 2), HUB_THICKNESS)
cutter = s3d.extrude("cutout", s3d.polygon(8, CUTOUT_POLYGON_RADIUS * 2), HUB_THICKNESS * 3)
cutter = s3d.at(cutter, z=-HUB_THICKNESS)
s3d.cut(hub, s3d.at(cutter, on=s3d.ring(NUM_HUB_CUTOUTS, HUB_RADIUS - CUTOUT_OFFSET)))