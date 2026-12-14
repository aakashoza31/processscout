import sand3d as s3d

OUTER_DIAMETER = 60.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 15.0
RIM_HEIGHT = 10.0
BORE_DIAMETER = 9.0
SPOKES_COUNT = 3
SPOKE_RADIUS = 4.0
body = s3d.cylinder("body", HUB_DIAMETER, HUB_HEIGHT)
rim = s3d.at(s3d.cylinder("rim", OUTER_DIAMETER, RIM_HEIGHT), z=HUB_HEIGHT)
s3d.join(body, rim)
spokes = s3d.at(s3d.cylinder("spoke", SPOKE_RADIUS * 2, HUB_HEIGHT), on=s3d.ring(SPOKES_COUNT, HUB_DIAMETER / 2))
s3d.join(body, spokes)
s3d.hole(body, BORE_DIAMETER)