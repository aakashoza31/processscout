import sand3d as s3d

LENGTH = 914.4
WIDTH = 330.2
DEPTH = 152.4
PRIMARY_CHAMFER = 25.4
SECONDARY_CHAMFER = 50.8
FINAL_CHAMFER = 38.1
BOSS_RADIUS = 38.1
SHELL_THICKNESS = 6.35
BOSS_LENGTH = 38.1
BOSS_X = 419.1
BOSS_Z = 39.17

body = s3d.box("Body", LENGTH, WIDTH, DEPTH)
s3d.chamfer(body, PRIMARY_CHAMFER, angle=20)
s3d.transform(body, y=19.05)
boss = s3d.tube("Boss", BOSS_RADIUS * 2, (BOSS_RADIUS - SHELL_THICKNESS) * 2, BOSS_LENGTH)
s3d.at(boss, x=BOSS_X, y=-146.05, z=BOSS_Z, rx=90)
s3d.join(body, boss)