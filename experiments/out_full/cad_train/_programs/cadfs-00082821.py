import sand3d as s3d

PLATE_LENGTH = 101.6
PLATE_WIDTH = 63.5
PLATE_THICKNESS = 25.4
HOLE_X = 38.1
HOLE_Y = 19.05
HOLE_RADIUS = 6.35
BOSS_RADIUS = 19.05
BOSS_INNER_RADIUS = 16.51
BOSS_BOTTOM = PLATE_THICKNESS
BOSS_GROOVE_BOTTOM = 38.1
BOSS_GROOVE_TOP = 50.8
BOSS_TOP = 63.5

part = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(part, HOLE_RADIUS * 2, on=s3d.grid(2, 2, HOLE_X * 2, HOLE_Y * 2))
lower_boss = s3d.cylinder("lower boss", BOSS_RADIUS * 2, BOSS_GROOVE_BOTTOM - BOSS_BOTTOM)
lower_boss = s3d.at(lower_boss, z=BOSS_BOTTOM)
groove_region = s3d.cylinder("groove region", BOSS_INNER_RADIUS * 2, BOSS_GROOVE_TOP - BOSS_GROOVE_BOTTOM)
groove_region = s3d.at(groove_region, z=BOSS_GROOVE_BOTTOM)
s3d.join(part, lower_boss, groove_region)
upper_boss = s3d.cylinder("upper boss", BOSS_RADIUS * 2, BOSS_TOP - BOSS_GROOVE_TOP)
upper_boss = s3d.at(upper_boss, z=BOSS_GROOVE_TOP)