import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
RING_HEIGHT = 10.0
RELIEF_WIDTH = 5.0
RELIEF_DEPTH = 2.0
RELIEF_COUNT = 12
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_RADIUS = 20.0
CHAMFER_SIZE = 1.0

ring = s3d.cylinder("Ring", OUTER_DIAMETER, RING_HEIGHT)
s3d.hole(ring, INNER_DIAMETER)
s3d.chamfer(ring, CHAMFER_SIZE, edges="top")
mid_radius = (INNER_DIAMETER / 2 + OUTER_DIAMETER / 2) / 2
slot = s3d.extrude("Relief pocket", s3d.rect(RELIEF_WIDTH, RING_HEIGHT), RELIEF_DEPTH)
slots = s3d.at(slot, on=s3d.ring(RELIEF_COUNT, mid_radius), z=RING_HEIGHT - RELIEF_DEPTH)
s3d.cut(ring, slots)
s3d.hole(ring, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, MOUNTING_HOLE_RADIUS))