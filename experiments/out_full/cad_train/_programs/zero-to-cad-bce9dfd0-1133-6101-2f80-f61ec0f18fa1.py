import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_LENGTH = 100.0
THICKNESS = 6.0
CHAMFER_ANGLE_DEG = 30.0
MOUNT_HOLE_DIA = 10.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 4.0
EDGE_MARGIN = 5.0
GUSSET_CUT_HEIGHT = 15.0
RIB_WIDTH = 20.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0

chamfer_distance = THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))
slot_pitch = (BASE_WIDTH - 2 * EDGE_MARGIN - SLOT_LENGTH) / 4
rib_taper = math.degrees(math.atan(chamfer_distance / RIB_HEIGHT))
plate_profile = s3d.poly([(-BASE_WIDTH / 2, -BASE_LENGTH / 2), (BASE_WIDTH / 2, -BASE_LENGTH / 2), (BASE_WIDTH / 2, BASE_LENGTH / 2 - GUSSET_CUT_HEIGHT), (BASE_WIDTH / 2 - GUSSET_CUT_HEIGHT, BASE_LENGTH / 2), (-BASE_WIDTH / 2, BASE_LENGTH / 2)])
plate = s3d.extrude("part", plate_profile, THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA)
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=s3d.grid(5, 1, slot_pitch))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT, taper=rib_taper, on=plate.face("top"))
s3d.join(plate, rib)