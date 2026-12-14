import sand3d as s3d

BASE_D = 40
BASE_H = 8
BOSS_D = 11
BOSS_H = 4
SLOT_L = 7
SLOT_D = 2
SLOT_TURN = 90
HOLE_D = 3
HOLE_OFFSET = 12

part = s3d.cylinder("disk", BASE_D, BASE_H)
boss = s3d.cylinder("boss", BOSS_D, BOSS_H)
s3d.pocket(boss, s3d.slot(SLOT_L, SLOT_D), depth=BOSS_H, on=boss.face("top").turn(rz=SLOT_TURN))
boss = s3d.at(boss, z=BASE_H)
s3d.join(part, boss)
s3d.hole(part, HOLE_D, on=(0, HOLE_OFFSET))