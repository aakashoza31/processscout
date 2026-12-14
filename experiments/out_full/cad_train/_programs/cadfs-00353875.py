import sand3d as s3d
OUTER_RADIUS = 17.5
INNER_RADIUS = 15.5
BASE_DEPTH = 5.0
POCKET_DEPTH = 3.0
RIM_HEIGHT = BASE_DEPTH
HUB_OUTER_RADIUS = 3.5
HUB_BORE_RADIUS = 1.5
HUB_HEIGHT = 6.0
SPOKE_ROOT_RADIUS = HUB_OUTER_RADIUS
SPOKE_TIP_RADIUS = INNER_RADIUS
SPOKE_COUNT = 5
CUT_DEPTH = 2.0
SEGMENT_COUNT = 96

part = s3d.cylinder("part", 2 * OUTER_RADIUS, BASE_DEPTH)
s3d.pocket(part, s3d.circle(2 * INNER_RADIUS), depth=POCKET_DEPTH, on=part.face("top"))
spoke_profile = s3d.poly([(SPOKE_ROOT_RADIUS, -2.15), (SPOKE_TIP_RADIUS, -1.89), (SPOKE_TIP_RADIUS, 1.89), (SPOKE_ROOT_RADIUS, 2.15)])
spoke = s3d.extrude("spoke", spoke_profile, CUT_DEPTH)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, 0))
s3d.join(part, spokes)
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_OUTER_RADIUS, HUB_HEIGHT), z=BASE_DEPTH - CUT_DEPTH)
s3d.join(part, hub)
s3d.hole(part, 2 * HUB_BORE_RADIUS, depth=BASE_DEPTH - CUT_DEPTH + HUB_HEIGHT + 2.0, on=(0, 0))