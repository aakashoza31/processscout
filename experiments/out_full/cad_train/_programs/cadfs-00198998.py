import sand3d as s3d

OUTER_RADIUS = 60.0
RIM_INNER_RADIUS = 58.8
RIM_WIDTH = OUTER_RADIUS - RIM_INNER_RADIUS
SPOKE_WIDTH = 1.2
HUB_RADIUS = 5.2
BORE_RADIUS = 4.0
DEPTH = 25.0
SPOKE_COUNT = 3
SPOKE_START = 4.8
SPOKE_LENGTH = OUTER_RADIUS - SPOKE_START
SPOKE_MIDPOINT = SPOKE_START + SPOKE_LENGTH / 2

rim = s3d.extrude("Rim", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.cut(rim, s3d.extrude("Rim cutout", s3d.circle(RIM_INNER_RADIUS * 2), DEPTH))
s3d.join(rim, s3d.extrude("Hub", s3d.circle(HUB_RADIUS * 2), DEPTH))
spoke = s3d.extrude("Spoke", s3d.rect(SPOKE_LENGTH, SPOKE_WIDTH), DEPTH)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, SPOKE_MIDPOINT, start=90))
s3d.join(rim, spokes)
s3d.hole(rim, BORE_RADIUS * 2)
