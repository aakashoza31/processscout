import sand3d as s3d

HUB_RADIUS = 30.0
HUB_THICKNESS = 15.0
BORE_DIA = 10.0
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 8.0
SLOT_OUTER_DIAMETER = 10.0
NUM_SLOTS = 7
FUSION_OVERLAP = 0.5

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS)
s3d.hole(hub, BORE_DIA)
flange = s3d.tube("flange", FLANGE_RADIUS * 2, HUB_RADIUS * 2, FLANGE_THICKNESS)
s3d.at(flange, z=HUB_THICKNESS - FUSION_OVERLAP)
s3d.join(hub, flange)
mid_radius = (FLANGE_RADIUS + HUB_RADIUS) / 2
slot_height = FLANGE_THICKNESS / 2
slot_z = HUB_THICKNESS + FLANGE_THICKNESS / 2 - FUSION_OVERLAP / 2
slot = s3d.extrude("slot cutter", s3d.polygon(7, SLOT_OUTER_DIAMETER), slot_height)
s3d.at(slot, z=slot_z)
s3d.cut(hub, s3d.at(slot, on=s3d.ring(NUM_SLOTS, mid_radius)))