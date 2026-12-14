import sand3d as s3d

KNOB_DIAMETER = 60
KNOB_HEIGHT = 20
RING_WIDTH = 5
RING_DEPTH = 4
KNURL_DEPTH = 1
KNURL_COUNT = 24
POCKET_WIDTH = 12
POCKET_DEPTH = 8
POCKET_HEIGHT = 10
FILLET_RADIUS = 2

body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
pocket = s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=POCKET_WIDTH / 2, y=KNOB_DIAMETER / 2 - POCKET_DEPTH / 2, z=(KNOB_HEIGHT - POCKET_HEIGHT) / 2)
s3d.cut(body, pocket)
ring = s3d.tube("Knurled ring", KNOB_DIAMETER + 2 * RING_WIDTH, KNOB_DIAMETER - 0.2, RING_DEPTH)
ring = s3d.at(ring, z=KNOB_HEIGHT - RING_DEPTH)
slot = s3d.box("Knurl slot cutter", RING_WIDTH, KNURL_DEPTH, RING_DEPTH + 2)
slot = s3d.at(slot, z=KNOB_HEIGHT - RING_DEPTH - (RING_DEPTH + 2) / 2)
slot_radius = KNOB_DIAMETER / 2 + RING_WIDTH / 2
s3d.cut(ring, s3d.at(slot, on=s3d.ring(KNURL_COUNT, slot_radius)))
s3d.join(body, ring)