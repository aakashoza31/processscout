import sand3d as s3d

OUTER_RADIUS = 25.4
INNER_RADIUS = 20.32
HUB_RADIUS = 7.9375
BORE_RADIUS = 2.54
RING_DEPTH = 6.35
SPOKE_DEPTH = 5.08
HUB_DEPTH = 9.525
SPOKE_WIDTH = 3.175
FILLET_RADIUS = 1.5875
SPOKE_COUNT = 8

rim = s3d.extrude("Rim", s3d.circle(2 * OUTER_RADIUS), RING_DEPTH)
s3d.hole(rim, 2 * INNER_RADIUS)
s3d.fillet(rim, FILLET_RADIUS, edges="top bottom")
hub = s3d.cylinder("Hub", 2 * HUB_RADIUS, HUB_DEPTH)
s3d.join(rim, hub)
spoke = s3d.box("Spoke", INNER_RADIUS, SPOKE_WIDTH, SPOKE_DEPTH)
spokes = s3d.at(spoke, on=s3d.ring(SPOKE_COUNT, INNER_RADIUS / 2))
s3d.join(rim, spokes)
s3d.hole(rim, 2 * BORE_RADIUS, depth=HUB_DEPTH)