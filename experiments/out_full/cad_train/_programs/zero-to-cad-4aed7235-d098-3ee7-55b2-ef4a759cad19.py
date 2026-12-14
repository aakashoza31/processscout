import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
RIB_BASE_WIDTH = 30.0
RIB_TOP_WIDTH = 15.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
SLOT_LENGTH = 60.0
SLOT_WIDTH = 5.0
SLOT_OFFSET_Y = 12.0
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 1.0

slot_center_y = -(BASE_WIDTH / 2 - SLOT_OFFSET_Y - SLOT_WIDTH / 2)
base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.cut(base, s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + 0.01), y=slot_center_y, z=-0.005))
rib_profile = s3d.poly([(-RIB_BASE_WIDTH / 2, 0), (-RIB_TOP_WIDTH / 2, RIB_HEIGHT), (RIB_TOP_WIDTH / 2, RIB_HEIGHT), (RIB_BASE_WIDTH / 2, 0)])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_THICKNESS), y=slot_center_y)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
s3d.fillet(base, FILLET_RADIUS, edges="side")