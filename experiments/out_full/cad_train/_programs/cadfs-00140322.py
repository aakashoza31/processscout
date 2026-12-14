import sand3d as s3d
import math

RIM_OUTER_RADIUS = 75
RIM_INNER_RADIUS = 65
RIM_DEPTH = 20
SPOKE_DEPTH = 10
SPOKE_WIDTH = 10
SPOKE_INNER_RADIUS = 14.49
HUB_RADIUS = 7.5
BORE_RADIUS = 2.5
HUB_DEPTH = 24
SPOKE_COUNT = 8

rim = s3d.at(s3d.tube("Wheel rim", RIM_OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, RIM_DEPTH), z=2)
spoke_length = RIM_INNER_RADIUS - SPOKE_INNER_RADIUS
spoke_center = (RIM_INNER_RADIUS + SPOKE_INNER_RADIUS) / 2
spokes = s3d.at(s3d.box("Spokes", spoke_length, SPOKE_WIDTH, SPOKE_DEPTH), on=s3d.ring(SPOKE_COUNT, spoke_center), z=7)
s3d.join(rim, spokes)
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_DEPTH)
s3d.join(rim, hub)
s3d.hole(rim, BORE_RADIUS * 2)
