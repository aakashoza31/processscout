import sand3d as s3d

PLATE_RADIUS = 26.5
BOSS_RADIUS = 11.5
BORE_RADIUS = 8.5
PLATE_THICKNESS = 4.0
BOSS_HEIGHT = 20.0
TAB_START_X = -26.5
TAB_END_X = -43.75
TAB_HALF_WIDTH = 9.96
TOOTH_PITCH = 2.5
TOOTH_DEPTH = 1.25
TOOTH_COUNT = 8
TOOTH_X = -8.71
TOOTH_INNER_X = -9.96

plate = s3d.at(s3d.cylinder("Part", PLATE_RADIUS * 2, PLATE_THICKNESS), x=8.625)
tab_profile = s3d.poly([(TAB_START_X + 8.625, 0), (TAB_END_X + 8.625, -TAB_HALF_WIDTH), (TAB_END_X + 8.625, TAB_HALF_WIDTH)])
tab = s3d.extrude("Tab", tab_profile, BOSS_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
s3d.join(plate, tab)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=8.625, z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, BORE_RADIUS * 2, on=(8.625, 0))
notch_profile = s3d.poly([(TOOTH_X + 8.625, 0), (TOOTH_INNER_X + 8.625, -TOOTH_PITCH / 2), (TOOTH_X + 8.625, -TOOTH_PITCH)])
notch = s3d.extrude("Notch cutter", notch_profile, BOSS_HEIGHT + 1, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
s3d.cut(plate, s3d.at(notch, on=s3d.grid(1, TOOTH_COUNT, 0, -TOOTH_PITCH).move(y=8.75)))