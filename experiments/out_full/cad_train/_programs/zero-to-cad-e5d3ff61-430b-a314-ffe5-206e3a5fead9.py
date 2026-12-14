import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
CARRIER_THICKNESS = 10.0
RIB_RADIAL_EXTENSION = 5.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 8.0
NUM_SLOTS = 12
CHAMFER_DISTANCE = 0.5

outer = OUTER_RADIUS + RIB_RADIAL_EXTENSION
carrier = s3d.cylinder("carrier", outer * 2, CARRIER_THICKNESS)
s3d.hole(carrier, INNER_RADIUS * 2)
slot_center_radius = OUTER_RADIUS + RIB_RADIAL_EXTENSION / 2
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, CARRIER_THICKNESS + 2)
slot = s3d.at(slot, on=s3d.ring(NUM_SLOTS, slot_center_radius), z=-1)
s3d.cut(carrier, slot)
s3d.chamfer(carrier, CHAMFER_DISTANCE, edges="top")