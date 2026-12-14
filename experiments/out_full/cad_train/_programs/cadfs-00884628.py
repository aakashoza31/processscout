import sand3d as s3d
OUTER_RADIUS = 37.5
RIM_INNER_RADIUS = 35.76
HUB_RADIUS = 8.6
HOLE_RADIUS = 6.5
LUG_RADIUS = 8.6
LUG_PITCH_RADIUS = 27.28
SPOKE_HALF_WIDTH = 6.6
THICKNESS = 5.0
BASE_Z = 25.0
SPOKE_COUNT = 3

wheel = s3d.tube("rim", OUTER_RADIUS * 2, RIM_INNER_RADIUS * 2, THICKNESS)
hub = s3d.tube("hub", HUB_RADIUS * 2, HOLE_RADIUS * 2, THICKNESS)
s3d.join(wheel, hub)
lugs = s3d.at(s3d.tube("lug", LUG_RADIUS * 2, HOLE_RADIUS * 2, THICKNESS), on=s3d.ring(SPOKE_COUNT, LUG_PITCH_RADIUS))
s3d.join(wheel, lugs)
spoke = s3d.extrude("spoke", s3d.poly([(0, SPOKE_HALF_WIDTH), (0, -SPOKE_HALF_WIDTH), (OUTER_RADIUS, 0)]), THICKNESS)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0))
s3d.join(wheel, spokes)
s3d.hole(wheel, HOLE_RADIUS * 2)
s3d.at(wheel, z=0)