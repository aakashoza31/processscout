import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 10.0
WALL_THICKNESS = 6.0
KEYWAY_WIDTH = 6.0
KEYWAY_HEIGHT = 4.0
KEYWAY_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 50.0
HOLE_DIAMETER = 5.0
COUNTERBORE_DIAMETER = 9.0
COUNTERBORE_DEPTH = 5.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0
RIB_LENGTH = 30.0
CHAMFER_SIZE = 0.5

base = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib_top = s3d.at(s3d.copy(rib), y=WIDTH / 2 - RIB_WIDTH / 2)
rib_bottom = s3d.at(s3d.copy(rib), y=-(WIDTH / 2 - RIB_WIDTH / 2))
s3d.delete(rib)
s3d.join(base, rib_top, rib_bottom)

s3d.hole(base, HOLE_DIAMETER, on=(-LENGTH / 2 + 15.0, 0.0), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, LENGTH - 2 * MOUNT_HOLE_OFFSET_X, WIDTH - 2 * MOUNT_HOLE_OFFSET_Y))
s3d.cut(base, s3d.at(s3d.box("Keyway", KEYWAY_LENGTH, KEYWAY_WIDTH, THICKNESS + THICKNESS / 50), z=-THICKNESS / 100))
s3d.cut(base, s3d.at(s3d.box("Clearance slot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS / 2 + THICKNESS / 100), x=-LENGTH / 4, y=WIDTH / 2 - SLOT_WIDTH / 2, z=-THICKNESS / 100))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")