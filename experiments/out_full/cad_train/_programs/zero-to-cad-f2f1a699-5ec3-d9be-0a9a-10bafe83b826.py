import sand3d as s3d

RING_OUTER_RADIUS = 30.0
RING_INNER_RADIUS = 20.0
RING_WIDTH = 12.0
THREAD_HEIGHT = 2.0
CHAMFER = 0.8
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_LENGTH = 8.0
VENT_SLOT_DEPTH = 3.0

base = s3d.revolve("BaseRing", [(0, RING_WIDTH + CHAMFER + 6), (RING_OUTER_RADIUS, RING_WIDTH + CHAMFER + 6), (RING_OUTER_RADIUS, 4.8 + 6), (RING_INNER_RADIUS, 4.8 + 6), s3d.arc(center=(RING_INNER_RADIUS, 2.4 + 6), r=2, start=90, end=270), (RING_INNER_RADIUS, 6), (0, 6)])
base = s3d.chamfer(base, CHAMFER)
thread_ring = s3d.cylinder("ThreadRing", 2 * (RING_OUTER_RADIUS + THREAD_HEIGHT), RING_WIDTH)
s3d.pocket(base, s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), depth=VENT_SLOT_DEPTH, on=base.face("top").move(y=RING_WIDTH / 2))