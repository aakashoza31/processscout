import sand3d as s3d
import math
OUTER_RIM_RADIUS = 47.0
INNER_RIM_RADIUS = 40.0
HUB_OUTER_RADIUS = 9.5
HUB_INNER_RADIUS = 7.5
RIM_HEIGHT = 15.0
SPOKE_HEIGHT = 10.0
SPOKE_HALF_WIDTH = 1.75
SEGMENT_COUNT = 128
rim = s3d.extrude("rim", s3d.circle(2 * OUTER_RIM_RADIUS), RIM_HEIGHT)
s3d.hole(rim, 2 * INNER_RIM_RADIUS)
hub = s3d.extrude("hub", s3d.circle(2 * HUB_OUTER_RADIUS), RIM_HEIGHT)
s3d.hole(hub, 2 * HUB_INNER_RADIUS)
spoke_length = 2 * math.sqrt(INNER_RIM_RADIUS ** 2 - SPOKE_HALF_WIDTH ** 2)
spoke = s3d.at(s3d.box("spoke", spoke_length, 2 * SPOKE_HALF_WIDTH, SPOKE_HEIGHT), z=0)
s3d.join(rim, hub, spoke)
