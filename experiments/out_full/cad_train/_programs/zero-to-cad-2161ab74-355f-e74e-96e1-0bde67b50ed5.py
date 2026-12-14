import sand3d as s3d

OUTER_DIAMETER = 70.0
COLLAR_THICKNESS = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 8.0
TAP_DIAMETER = 10.0
CHAMFER_DISTANCE = 2.0
CHAMFER_ANGLE = 30.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 50.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0

BASE_RADIUS = OUTER_DIAMETER / 2
RIB_RADIUS = BASE_RADIUS + RIB_WIDTH
RIB_BOTTOM = COLLAR_THICKNESS - RIB_HEIGHT
SLOT_BOTTOM = COLLAR_THICKNESS / 2

collar = s3d.cylinder("Collar", OUTER_DIAMETER, RIB_BOTTOM)
rib = s3d.at(s3d.cylinder("Raised rib", 2 * RIB_RADIUS, RIB_HEIGHT), z=RIB_BOTTOM)
s3d.join(collar, rib)
s3d.hole(collar, TAP_DIAMETER, depth=RIB_BOTTOM)
s3d.hole(collar, MOUNT_HOLE_DIA, depth=RIB_BOTTOM, on=s3d.grid(2, 1, MOUNT_SPACING))
slot_profile = s3d.poly([(-13, -2.5), (13, -2.5), (15, -0.5), (15, 0.5), (13, 2.5), (-13, 2.5), (-15, 0.5), (-15, -0.5)])
slot_tool = s3d.at(s3d.extrude("Slot cavity", slot_profile, RIB_BOTTOM - SLOT_BOTTOM), z=SLOT_BOTTOM)
s3d.cut(collar, slot_tool)