import sand3d as s3d

BASE_MAJOR = 80.0
BASE_MINOR = 50.0
BASE_THICKNESS = 10.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 60.0
SLOT_OFFSET_FROM_EDGE = 2.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 20.0
HOLE_DEPTH = 8.0
CHAMFER_DIST = 1.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 6.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 30.0
RIB_DEPTH = 4.0

base = s3d.extrude("Base", s3d.ellipse(BASE_MAJOR, BASE_MINOR), BASE_THICKNESS)
slot_y = BASE_MINOR / 2 - SLOT_WIDTH / 2 - SLOT_OFFSET_FROM_EDGE
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, BASE_THICKNESS * 2), y=slot_y)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING))
recesses = s3d.at(s3d.box("Recess cutter", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH + BASE_THICKNESS), on=s3d.grid(2, 1, HOLE_SPACING / 2), z=BASE_THICKNESS - RIB_DEPTH)
s3d.cut(base, recesses)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER_DIST)
rim = s3d.cone("Boss rim", BOSS_DIAMETER, CHAMFER_DIST, d2=BOSS_DIAMETER - 2 * CHAMFER_DIST)
s3d.join(boss, s3d.at(rim, z=BOSS_HEIGHT - CHAMFER_DIST))
boss = s3d.at(boss, z=BASE_THICKNESS)
bosses = s3d.at(boss, on=s3d.grid(2, 2, BASE_MAJOR / 2, BASE_MINOR / 2))
s3d.join(base, bosses)