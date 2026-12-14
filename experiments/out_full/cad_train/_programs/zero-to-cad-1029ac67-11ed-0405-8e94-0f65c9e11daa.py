import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 20.0
TAPER_ANGLE = 10.0
FILLET_RADIUS = 2.0
WALL_THICKNESS = 4.0
MOUNT_HOLE_DIA = 6.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 30.0
RIB_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 10.0
CHAMFER_SIZE = 1.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 6.0

base = s3d.at(s3d.extrude("Parametric part", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_HEIGHT, taper=TAPER_ANGLE), z=BOSS_HEIGHT)
rib = s3d.at(s3d.box("Top rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=BASE_HEIGHT + BOSS_HEIGHT)
boss = s3d.at(s3d.cylinder("Bottom boss", BOSS_DIA, BOSS_HEIGHT), x=-BASE_LENGTH / 4)
s3d.join(base, rib, boss)
s3d.hole(base, MOUNT_HOLE_DIA, depth=BASE_HEIGHT + RIB_HEIGHT + BOSS_HEIGHT, on=(0, 0))
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH + 2.0, SLOT_LENGTH), y=BASE_WIDTH / 2 - SLOT_DEPTH / 2 + 1.0, z=BOSS_HEIGHT + BASE_HEIGHT / 2 + (BASE_HEIGHT / 2 - SLOT_DEPTH / 2))
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_SIZE, angle=TAPER_ANGLE)