import sand3d as s3d

HUB_RADIUS = 25.0
HUB_HEIGHT = 10.0
BEARING_SEAT_RADIUS = 25.0
OUTER_RING_RADIUS = 40.0
OUTER_RING_HEIGHT = 15.0

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
ring = s3d.tube("outer ring", OUTER_RING_RADIUS * 2, BEARING_SEAT_RADIUS * 2, OUTER_RING_HEIGHT)
s3d.join(ring, hub)