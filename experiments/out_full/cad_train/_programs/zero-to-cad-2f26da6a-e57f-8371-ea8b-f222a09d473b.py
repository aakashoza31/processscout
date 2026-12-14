import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 12.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
SLOT_DEPTH = 10.0
NOTCH_RADIUS = 8.0
NOTCH_DEPTH = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 4.0

base_profile = s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE)
result = s3d.extrude("Base", base_profile, BASE_THICKNESS)
inner_profile = s3d.rect(BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE)
cavity_tool = s3d.at(s3d.extrude("Cavity", inner_profile, BASE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(result, cavity_tool)
slot_tool = s3d.at(s3d.box("Slot", SLOT_DEPTH + WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT), x=BASE_LENGTH / 2 - SLOT_DEPTH / 2, z=BASE_THICKNESS / 2)
s3d.cut(result, slot_tool)
s3d.hole(result, 2 * NOTCH_RADIUS, depth=NOTCH_DEPTH, on=result.face("top"))
s3d.hole(result, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), x=BASE_LENGTH / 2 - RIB_WIDTH / 2, y=BASE_WIDTH / 2 - RIB_HEIGHT / 2, z=-RIB_DEPTH)
rib_left = s3d.transform(s3d.copy(ribs), mirror="x")
rib_back = s3d.transform(s3d.copy(ribs), mirror="y")
rib_back_left = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(result, ribs, rib_left, rib_back, rib_back_left)