import sand3d as s3d

WIDTH = 60.0
DEPTH = 45.0
THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
CHAMFER = 0.8
EDGE_SETBACK = 1.0
CUTTER_EXTRA = 1.0
SLOT_CUT_DEPTH = THICKNESS + CUTTER_EXTRA
TOTAL_HEIGHT = THICKNESS + RIB_HEIGHT

plate = s3d.box("Lid support", WIDTH, DEPTH, THICKNESS)
rib = s3d.at(s3d.box("Central rib", RIB_WIDTH, DEPTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(plate, rib)
slot = s3d.box("Slot cutter", SLOT_CUT_DEPTH, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=WIDTH / 2 - EDGE_SETBACK + SLOT_CUT_DEPTH / 2, z=THICKNESS / 2 - SLOT_LENGTH / 2)
slot_other = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(plate, slot, slot_other)
s3d.chamfer(plate, CHAMFER, edges="side")