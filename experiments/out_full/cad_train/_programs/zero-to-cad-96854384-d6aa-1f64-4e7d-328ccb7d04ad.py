import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
RING_HEIGHT = 10.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = OUTER_DIAMETER / 2 - INNER_DIAMETER / 2 - 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 15.0
CHAMFER_DISTANCE = 0.5

ring = s3d.cylinder("Ring", OUTER_DIAMETER, RING_HEIGHT)
s3d.hole(ring, INNER_DIAMETER)
s3d.pocket(ring, s3d.circle((INNER_DIAMETER + 2 * GROOVE_WIDTH)), depth=GROOVE_DEPTH, on=ring.face("top"))
s3d.chamfer(ring, CHAMFER_DISTANCE, edges="bottom")
slot_center_x = OUTER_DIAMETER / 2 - SLOT_DEPTH / 2
slot = s3d.at(s3d.box("Radial slot cutter", SLOT_DEPTH, SLOT_WIDTH, RING_HEIGHT), x=slot_center_x)
s3d.cut(ring, slot)
hole_offset = OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET
s3d.hole(ring, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_offset, 2 * hole_offset))