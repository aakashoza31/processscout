import sand3d as s3d

LENGTH = 60.0
WIDTH = 30.0
THICKNESS = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 10.0
CHAMFER_DISTANCE = 0.5

base = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
rib = s3d.at(s3d.box("Rib", LENGTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)
slot_center_x = -LENGTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
cutter_depth = THICKNESS + RIB_HEIGHT + 2 * (THICKNESS / 10)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), cutter_depth), x=slot_center_x, z=THICKNESS + RIB_HEIGHT / 2 - cutter_depth / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")