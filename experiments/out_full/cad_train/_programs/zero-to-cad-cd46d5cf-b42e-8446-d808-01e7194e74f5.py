import sand3d as s3d
JAW_LENGTH = 80.0
JAW_HEIGHT = 20.0
JAW_WIDTH = 30.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 4.0
CHAMFER_DIST = 2.0

jaw = s3d.at(s3d.box("Jaw", JAW_LENGTH, JAW_HEIGHT, JAW_WIDTH), x=-2.0)
slot = s3d.at(s3d.box("Slot tool", JAW_LENGTH + RIB_THICKNESS + 2.0, SLOT_WIDTH, SLOT_DEPTH), x=-2.0, z=(JAW_HEIGHT - SLOT_DEPTH) / 2)
s3d.cut(jaw, slot)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=JAW_LENGTH / 2, z=JAW_WIDTH / 2 - RIB_HEIGHT / 2)
s3d.join(jaw, rib)
s3d.chamfer(jaw, CHAMFER_DIST, edges="side")