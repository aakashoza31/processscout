import sand3d as s3d

OUTER_RADIUS = 35.5
RIM_INNER_RADIUS = 33.0
RIM_THICKNESS = 4.0
HUB_RADIUS = 5.0
HUB_HEIGHT = 12.0
BORE_RADIUS = 3.05
SPOKE_INNER_RADIUS = 3.05
SPOKE_OUTER_RADIUS = OUTER_RADIUS
SPOKE_WIDTH = 1.25
SPOKE_THICKNESS = 2.1
SPOKE_COUNT = 3
FILLET_RADIUS = 0.5

rim = s3d.tube("rim", OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, RIM_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT), z=RIM_THICKNESS)
spoke_length = SPOKE_OUTER_RADIUS - SPOKE_INNER_RADIUS
spoke_center = (SPOKE_OUTER_RADIUS + SPOKE_INNER_RADIUS) / 2
spoke = s3d.box("spoke", spoke_length, SPOKE_WIDTH, SPOKE_THICKNESS)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, spoke_center))
rim = s3d.join(rim, spokes, hub)
s3d.hole(rim, BORE_RADIUS * 2, on=(0, 0), depth=RIM_THICKNESS + HUB_HEIGHT)
s3d.soften(rim, FILLET_RADIUS, angle=25)
