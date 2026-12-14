import sand3d as s3d

PLATE_LENGTH = 406.4
PLATE_WIDTH = 152.4
PLATE_THICKNESS = 19.05
BOSS_X = -127.0
BORE_RADIUS = 44.45
BOSS_RADIUS = 50.8
BOSS_HEIGHT = 63.5
RELIEF_OUTER_WIDTH = 19.05
RELIEF_INNER_WIDTH = 6.35
RELIEF_OUTER_HEIGHT = 9.525
RELIEF_INNER_HEIGHT = 6.35

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_X, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, BORE_RADIUS * 2, on=(BOSS_X, 0))
outer_relief = s3d.extrude("Outer relief", s3d.rect(RELIEF_OUTER_WIDTH, PLATE_WIDTH + 2), RELIEF_OUTER_HEIGHT)
outer_relief = s3d.at(outer_relief, x=PLATE_LENGTH / 2 - RELIEF_OUTER_WIDTH / 2)
outer_reliefs = [outer_relief, s3d.transform(s3d.copy(outer_relief), mirror="x")]
s3d.cut(plate, outer_reliefs)
inner_relief = s3d.extrude("Inner relief", s3d.rect(RELIEF_INNER_WIDTH, PLATE_WIDTH + 2), RELIEF_INNER_HEIGHT)
inner_relief = s3d.at(inner_relief, x=PLATE_LENGTH / 2 - RELIEF_OUTER_WIDTH - RELIEF_INNER_WIDTH / 2)
inner_reliefs = [inner_relief, s3d.transform(s3d.copy(inner_relief), mirror="x")]
s3d.cut(plate, inner_reliefs)