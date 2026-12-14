import sand3d as s3d
BASE_WIDTH = 80
BASE_HEIGHT = 40
BASE_THICKNESS = 6
BOSS_WIDTH = 30
BOSS_HEIGHT = 18
BOSS_THICKNESS = 12
SHAFT_RADIUS = 5
SLOT_WIDTH = 5
SLOT_LENGTH = 35
CHAMFER_BASE = 1.5
CHAMFER_BOSS = 1.0
base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, chamfer=CHAMFER_BASE), BASE_THICKNESS)
boss = s3d.at(s3d.extrude("boss", s3d.rect(BOSS_WIDTH, BOSS_HEIGHT, chamfer=CHAMFER_BOSS), BOSS_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, SHAFT_RADIUS * 2)
slot = s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + BOSS_THICKNESS + BASE_THICKNESS)
s3d.cut(base, s3d.at(slot, z=-BASE_THICKNESS / 2, rz=45), s3d.at(s3d.copy(slot), z=-BASE_THICKNESS / 2, rz=-45))