import sand3d as s3d

OUTER_RADIUS = 28.5
RIM_WIDTH = 1.5
INNER_RADIUS = OUTER_RADIUS - RIM_WIDTH
BASE_THICKNESS = 1.5
HUB_OUTER_RADIUS = 5.0
HUB_INNER_RADIUS = 3.5
HUB_BOTTOM = -0.5
HUB_TOP = 2.0
SPOKE_WIDTH = 1.5
SPOKE_INNER_RADIUS = HUB_OUTER_RADIUS - 0.2
SPOKE_LENGTH = OUTER_RADIUS - SPOKE_INNER_RADIUS + 2.0
BEVEL_RADIUS = 0.12
BEVEL_SEGMENTS = 2

rim = s3d.tube("rim", OUTER_RADIUS * 2, INNER_RADIUS * 2, BASE_THICKNESS)
spoke_profile = s3d.rect(SPOKE_LENGTH, SPOKE_WIDTH)
spokes = s3d.extrude("spokes", spoke_profile, BASE_THICKNESS)
spokes = s3d.at(spokes, on=s3d.ring(4, (SPOKE_INNER_RADIUS + OUTER_RADIUS) / 2), z=0)
s3d.join(rim, spokes)
hub = s3d.tube("hub", HUB_OUTER_RADIUS * 2, HUB_INNER_RADIUS * 2, HUB_TOP - HUB_BOTTOM)
hub = s3d.at(hub, z=HUB_BOTTOM)
s3d.join(rim, hub)
s3d.soften(rim, BEVEL_RADIUS, angle=20)
