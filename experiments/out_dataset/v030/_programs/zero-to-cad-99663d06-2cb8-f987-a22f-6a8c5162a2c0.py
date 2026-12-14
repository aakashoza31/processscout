import sand3d as s3d

OUTER_DIAMETER = 80.0
KNOB_THICKNESS = 15.0
BORE_DIAMETER = 20.0
RING_THICKNESS = 6.0
SLOT_WIDTH = 5.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0

base = s3d.cylinder("Knob", OUTER_DIAMETER, KNOB_THICKNESS)
s3d.hole(base, BORE_DIAMETER)
slot_center_x = OUTER_DIAMETER / 2 - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, KNOB_THICKNESS + 2.0, KNOB_THICKNESS + 2.0), x=slot_center_x, z=-1.0)
s3d.cut(base, slot)
rib_radius = BORE_DIAMETER / 2 + RING_THICKNESS / 2
rib = s3d.chamfer(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), CHAMFER_SIZE)
ribs = s3d.at(rib, on=s3d.ring(2, rib_radius), z=KNOB_THICKNESS)
s3d.join(base, ribs)