import sand3d as s3d

HUB_HOLE_RADIUS = 7.62
HUB_RADIUS = 50.8
INNER_RING_RADIUS = 190.5
OUTER_RADIUS = 209.55
PART_DEPTH = 44.45
FILLET_RADIUS = 5.08
SPOKE_WIDTH = 19.05

body = s3d.tube("wheel", OUTER_RADIUS * 2, INNER_RING_RADIUS * 2, PART_DEPTH)
hub = s3d.tube("hub", HUB_RADIUS * 2, HUB_HOLE_RADIUS * 2, PART_DEPTH)
spokes = s3d.at(s3d.box("spoke", INNER_RING_RADIUS - HUB_RADIUS, SPOKE_WIDTH, PART_DEPTH), on=s3d.ring(4, (INNER_RING_RADIUS + HUB_RADIUS) / 2))
s3d.join(body, hub, spokes)
s3d.soften(body, FILLET_RADIUS, angle=20)