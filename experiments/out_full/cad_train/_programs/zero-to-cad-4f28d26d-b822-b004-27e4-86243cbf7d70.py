import sand3d as s3d

BASE_RADIUS = 15.0
BASE_HEIGHT = 20.0
SHOULDER_RADIUS = 22.0
SHOULDER_HEIGHT = 10.0
TOP_RADIUS = 12.0
TOP_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
CHAMFER = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 2.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_OFFSET = 5.0

shoulder_top = BASE_HEIGHT + SHOULDER_HEIGHT
overall_height = BASE_HEIGHT + SHOULDER_HEIGHT + TOP_HEIGHT
slot_center_x = (BASE_RADIUS + SHOULDER_RADIUS) / 2
slot_center_z = BASE_HEIGHT / 2
rib_radius = SHOULDER_RADIUS + RIB_OFFSET

part = s3d.cylinder("Spacer", 2 * BASE_RADIUS, BASE_HEIGHT)
shoulder = s3d.at(s3d.cylinder("Shoulder", 2 * SHOULDER_RADIUS, SHOULDER_HEIGHT), z=BASE_HEIGHT)
top = s3d.at(s3d.cylinder("Top", 2 * TOP_RADIUS, TOP_HEIGHT), z=shoulder_top)
part = s3d.join(part, shoulder, top)
s3d.hole(part, HOLE_DIAMETER)
slot = s3d.at(s3d.box("Slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH), x=slot_center_x, y=-SLOT_WIDTH / 2, z=slot_center_z - SLOT_LENGTH / 2)
part = s3d.cut(part, slot)
rib = s3d.at(s3d.cylinder("Rib", 2 * rib_radius, RIB_HEIGHT), z=overall_height - RIB_HEIGHT)
part = s3d.join(part, rib)