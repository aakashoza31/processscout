import sand3d as s3d

OUTER_RADIUS = 152.4
WALL_THICKNESS = 6.35
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
BODY_HEIGHT = 304.8
FLOOR_THICKNESS = 12.7
CONE_HEIGHT = 177.8
CONE_BASE_RADIUS = 146.05
BOSS_OUTER_RADIUS = 19.05
BOSS_INNER_RADIUS = 12.7
BOSS_HEIGHT = 114.3
BOSS_X = -76.2
THROUGH_HOLE_DEPTH = 165.1

cup = s3d.cylinder("cup", OUTER_RADIUS * 2, BODY_HEIGHT)
interior = s3d.at(s3d.cylinder("interior", INNER_RADIUS * 2, BODY_HEIGHT - FLOOR_THICKNESS), z=FLOOR_THICKNESS)
s3d.cut(cup, interior)
underside = s3d.at(s3d.cone("underside", CONE_BASE_RADIUS * 2, CONE_HEIGHT), rx=180)
s3d.join(cup, underside)
boss = s3d.at(s3d.cylinder("boss", BOSS_OUTER_RADIUS * 2, BOSS_HEIGHT), x=BOSS_X, z=FLOOR_THICKNESS)
s3d.join(cup, boss)
s3d.hole(cup, BOSS_INNER_RADIUS * 2, on=(BOSS_X, 0), depth=THROUGH_HOLE_DEPTH)
s3d.at(cup, z=CONE_HEIGHT)