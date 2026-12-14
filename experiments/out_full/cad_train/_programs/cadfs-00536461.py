import sand3d as s3d
import math
OUTER_RADIUS = 254.0
HUB_HOLE_RADIUS = 4.7625
WHEEL_DEPTH = 50.8
RIM_INNER_RADIUS = 215.0
HUB_RADIUS = 24.0
SPOKE_COUNT = 8
SPOKE_ROOT_WIDTH = 15.0
SPOKE_TIP_WIDTH = 34.0
RIM_BEVEL = 12.7
rim = s3d.cylinder("wheel", OUTER_RADIUS * 2, WHEEL_DEPTH)
rim = s3d.chamfer(rim, RIM_BEVEL, edges=["top", "bottom"])
inner = s3d.cylinder("rim opening", RIM_INNER_RADIUS * 2, WHEEL_DEPTH + 4.0)
rim = s3d.cut(rim, s3d.at(inner, z=-2.0))
hub = s3d.cylinder("hub", HUB_RADIUS * 2, WHEEL_DEPTH)
rim = s3d.join(rim, hub)
spoke = s3d.extrude("spoke", s3d.poly([(HUB_RADIUS, -SPOKE_ROOT_WIDTH / 2), (RIM_INNER_RADIUS, -SPOKE_TIP_WIDTH / 2), (RIM_INNER_RADIUS, SPOKE_TIP_WIDTH / 2), (HUB_RADIUS, SPOKE_ROOT_WIDTH / 2)]), WHEEL_DEPTH)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0))
rim = s3d.join(rim, spokes)
s3d.hole(rim, HUB_HOLE_RADIUS * 2)