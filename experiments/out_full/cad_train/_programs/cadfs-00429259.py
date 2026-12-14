import sand3d as s3d

SIDE_LENGTH = 20
BOSS_RADIUS = 7.5
BOSS_DEPTH = 10
BORE_RADIUS = 7.5
BORE_DEPTH = 25

part = s3d.at(s3d.box("Part", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH), y=-SIDE_LENGTH / 4)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), y=SIDE_LENGTH / 4, z=SIDE_LENGTH / 2, rx=-90)
s3d.join(part, boss)
s3d.hole(part, 2 * BORE_RADIUS, on=(0, -SIDE_LENGTH / 4), depth=BORE_DEPTH)