import sand3d as s3d

WIDTH = 60
LENGTH = 80
THICKNESS = 5
BOSS_DIA = 30
BOSS_H = 10
FILLET_R = 2

base = s3d.extrude("Base", s3d.rect(WIDTH, LENGTH, r=FILLET_R), THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_H + THICKNESS / 2), z=THICKNESS - THICKNESS / 2)
s3d.join(base, boss)