import sand3d as s3d

OUTER_RADIUS = 40
INNER_RADIUS = 20
RING_HEIGHT = 10
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 8
SLOT_DEPTH = 6

ring = s3d.tube("Spacer", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, RING_HEIGHT)
s3d.chamfer(ring, CHAMFER_SIZE, angle=30)
slot = s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, RING_HEIGHT + 2 * CHAMFER_SIZE)
slots = s3d.at(slot, x=OUTER_RADIUS, z=-(RING_HEIGHT + 2 * CHAMFER_SIZE) / 2, on=s3d.ring(4, 0))
s3d.cut(ring, slots)