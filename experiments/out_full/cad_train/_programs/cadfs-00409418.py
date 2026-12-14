import sand3d as s3d
HUB_RADIUS = 15.285
HUB_DEPTH = 15.0
HUB_OFFSET = 25.0
RIM_INNER_RADIUS = 55.0
RIM_OUTER_RADIUS = 57.4
RIM_DEPTH = 12.73
RIM_OFFSET = 25.0
SPOKE_COUNT = 8
SPOKE_WIDTH = 1.41
SPOKE_INNER_RADIUS = HUB_RADIUS - 1.0
SPOKE_OUTER_RADIUS = RIM_OUTER_RADIUS + 1.0
BORE_RADIUS = 3.5
COUNTERBORE_RADIUS = 12.5
COUNTERBORE_DEPTH = 5.0
wheel = s3d.cylinder("Wheel", HUB_RADIUS * 2, HUB_DEPTH)
rim = s3d.tube("Rim", RIM_OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, RIM_DEPTH)
rim = s3d.at(rim, z=(HUB_DEPTH - RIM_DEPTH) / 2)
s3d.join(wheel, rim)
spoke_length = SPOKE_OUTER_RADIUS - SPOKE_INNER_RADIUS
spoke_center = (SPOKE_OUTER_RADIUS + SPOKE_INNER_RADIUS) / 2
spoke = s3d.box("Spoke", spoke_length, SPOKE_WIDTH, RIM_DEPTH)
spoke = s3d.at(spoke, x=spoke_center, z=(HUB_DEPTH - RIM_DEPTH) / 2)
s3d.join(wheel, s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0)))
s3d.hole(wheel, COUNTERBORE_RADIUS * 2, depth=COUNTERBORE_DEPTH, on=wheel.face("top"))
s3d.hole(wheel, BORE_RADIUS * 2)
