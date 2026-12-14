import sand3d as s3d

FLANGE_TOTAL_WIDTH = 80.0
FLANGE_HEIGHT = 30.0
FLANGE_THICKNESS = 8.0
BRIDGE_WIDTH = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 40.0
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 1.0

plate = s3d.box("Flange", FLANGE_TOTAL_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS)
wing_width = (FLANGE_TOTAL_WIDTH - BRIDGE_WIDTH) / 2.0
wing_center = BRIDGE_WIDTH / 2.0 + wing_width / 2.0
slot = s3d.box("slot tool", SLOT_LENGTH, SLOT_WIDTH, FLANGE_THICKNESS)
slot_pair = s3d.at(slot, on=[s3d.Frame((-wing_center, 0, 0)), s3d.Frame((wing_center, 0, 0))])
s3d.cut(plate, slot_pair)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")