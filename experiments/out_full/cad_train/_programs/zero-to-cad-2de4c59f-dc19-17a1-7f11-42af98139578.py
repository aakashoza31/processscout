import sand3d as s3d

HUB_OUTER_DIA = 80.0
HUB_THICKNESS = 20.0
BORE_DIA = 20.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 30.0
NUM_SLOTS = 4
RIM_CHAMFER = 2.0

hub = s3d.extrude("Hub", s3d.circle(HUB_OUTER_DIA), HUB_THICKNESS)
s3d.hole(hub, BORE_DIA)
slot_center_radius = HUB_OUTER_DIA / 2 - SLOT_LENGTH / 2
slot = s3d.extrude("slot", s3d.poly([(-SLOT_WIDTH / 2 + RIM_CHAMFER, -SLOT_LENGTH / 2), (SLOT_WIDTH / 2 - RIM_CHAMFER, -SLOT_LENGTH / 2), (SLOT_WIDTH / 2, -SLOT_LENGTH / 2 + RIM_CHAMFER), (SLOT_WIDTH / 2, SLOT_LENGTH / 2 - RIM_CHAMFER), (SLOT_WIDTH / 2 - RIM_CHAMFER, SLOT_LENGTH / 2), (-SLOT_WIDTH / 2 + RIM_CHAMFER, SLOT_LENGTH / 2), (-SLOT_WIDTH / 2, SLOT_LENGTH / 2 - RIM_CHAMFER), (-SLOT_WIDTH / 2, -SLOT_LENGTH / 2 + RIM_CHAMFER)]), HUB_THICKNESS)
slot = s3d.at(slot, x=slot_center_radius)
s3d.cut(hub, s3d.at(slot, on=s3d.ring(NUM_SLOTS, 0)))