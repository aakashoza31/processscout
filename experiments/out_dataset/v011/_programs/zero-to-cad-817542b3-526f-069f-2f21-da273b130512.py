import sand3d as s3d

OUTER_DIAMETER = 80.0
RING_HEIGHT = 15.0
WALL_THICKNESS = 5.0
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_FILLET_RADIUS = 1.0
SLOT_DEPTH = WALL_THICKNESS + 0.2
CHAMFER_DISTANCE = 0.8
OUTER_CHAMFER = 1.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
ring = s3d.revolve("Ring", [(inner_radius, 0), (outer_radius, 0), (outer_radius, RING_HEIGHT - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, RING_HEIGHT), (inner_radius + CHAMFER_DISTANCE, RING_HEIGHT), (inner_radius, RING_HEIGHT - CHAMFER_DISTANCE)])
slot_length = outer_radius + WALL_THICKNESS - (outer_radius - WALL_THICKNESS / 2)
slot_center_x = outer_radius - WALL_THICKNESS / 2 + slot_length / 2
slot = s3d.extrude("Slot cutter", s3d.rect(slot_length, SLOT_WIDTH, r=SLOT_FILLET_RADIUS), RING_HEIGHT)
slot = s3d.at(slot, x=slot_center_x, z=-RING_HEIGHT / 2)
other_slot = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(ring, slot, other_slot)