import sand3d as s3d
import math

HUB_DIAMETER = 40.0
HUB_HEIGHT = 85.0
RIM_DIAMETER = 240.0
RIM_RADIAL_TUBE = 35.0
RIM_VERTICAL_TUBE = 30.0
RIM_HEIGHT = 105.0
SPOKE_DIAMETER = 20.0
SPOKE_REACH = 120.0
SPOKE_START_HEIGHT = 63.8
SPOKE_END_HEIGHT = 105.0
SPOKE_COUNT = 4

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT)
s3d.fillet(hub, 5.0, edges="top bottom")
rim = s3d.torus("rim", RIM_DIAMETER, RIM_RADIAL_TUBE)
s3d.scale(rim, (1, 1, RIM_VERTICAL_TUBE / RIM_RADIAL_TUBE))
s3d.transform(rim, z=RIM_HEIGHT - RIM_VERTICAL_TUBE / 2)
path = s3d.spline([(0, 0, SPOKE_START_HEIGHT), (30, 0, 70.237), (60, 0, 84.402), (90, 0, 98.567), (120, 0, SPOKE_END_HEIGHT)], tangents=((1, 0, 0), (1, 0, 0)))
spoke = s3d.sweep("spoke", s3d.circle(SPOKE_DIAMETER), path)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0))
s3d.join(hub, rim, spokes)
