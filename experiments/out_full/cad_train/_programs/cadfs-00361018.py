import sand3d as s3d

ROD_RADIUS = 51
ROD_LENGTH = 1800
BOSS_RADIUS = 90
BOSS_LENGTH = 200
HOLE_RADIUS = 38
HOLE_DEPTH = 25

rod = s3d.cylinder("Rod", ROD_RADIUS * 2, ROD_LENGTH)
boss = s3d.transform(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_LENGTH), x=-BOSS_LENGTH / 2, z=ROD_LENGTH, ry=90)
s3d.join(rod, boss)
s3d.hole(rod, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((BOSS_LENGTH / 2, 0, ROD_LENGTH), normal=(-1, 0, 0)))