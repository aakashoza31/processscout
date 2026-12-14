import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 10.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_LENGTH = BASE_LENGTH - 20.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = BASE_LENGTH - 20.0
SLOT_DEPTH = BASE_THICKNESS - 2.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING_X = BASE_LENGTH - 40.0
HOLE_SPACING_Y = BASE_WIDTH - 30.0
CHAMFER = 1.0

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib)
slot_offset_y = BASE_WIDTH / 2 - SLOT_WIDTH / 2 - 2.0
slot_floor_z = BASE_THICKNESS - SLOT_DEPTH
slot_tool = s3d.at(s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + RIB_HEIGHT - slot_floor_z + 1.0), y=slot_offset_y, z=slot_floor_z)
s3d.cut(base, slot_tool)
hole_frames = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=BASE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_THICKNESS + 1.0, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=hole_frames)
s3d.chamfer(base, CHAMFER, edges="top")