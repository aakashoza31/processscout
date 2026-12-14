import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 60.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BORE_DIAMETER = 20.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 30.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 8.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
CHAMFER_DISTANCE = 2.0

housing = s3d.extrude("Housing", s3d.rect(HOUSING_LENGTH, HOUSING_WIDTH, chamfer=CHAMFER_DISTANCE), HOUSING_HEIGHT)
s3d.hole(housing, BORE_DIAMETER)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))

slot_depth = WALL_THICKNESS + WALL_THICKNESS / 2 + 0.01
slot_y_cut = s3d.box("Y slot cutter", SLOT_LENGTH + 0.01, slot_depth + 0.01, SLOT_WIDTH + 0.01)
slot_y_cut = s3d.at(slot_y_cut, y=HOUSING_WIDTH / 2 - WALL_THICKNESS / 2 + 0.01 / 2, z=HOUSING_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(housing, slot_y_cut, s3d.transform(s3d.copy(slot_y_cut), mirror="y"))
slot_x_cut = s3d.box("X slot cutter", slot_depth + 0.01, SLOT_WIDTH + 0.01, SLOT_LENGTH + 0.01)
slot_x_cut = s3d.at(slot_x_cut, x=HOUSING_LENGTH / 2 - WALL_THICKNESS / 2 + 0.01 / 2, z=HOUSING_HEIGHT / 2 - SLOT_LENGTH / 2)
s3d.cut(housing, slot_x_cut, s3d.transform(s3d.copy(slot_x_cut), mirror="x"))

rib = s3d.box("Rib", RIB_WIDTH, HOUSING_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT + 0.01)
rib_x = HOUSING_LENGTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2
rib = s3d.at(rib, x=rib_x, z=HOUSING_HEIGHT - 0.01 / 2)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(housing, rib, rib_other)