import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
HEIGHT = 20.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
LID_FIX_HOLE_DIAMETER = 4.0
LID_FIX_HOLE_DEPTH = 5.0
LID_FIX_HOLE_COUNT = 4
LID_FIX_HOLE_ANGLE_OFFSET = 0.0
CHAMFER = 0.5

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HEIGHT - BOSS_HEIGHT)
s3d.join(part, boss)
bar = s3d.at(s3d.box("bar", OUTER_RADIUS + 2, WALL_THICKNESS, BOSS_HEIGHT), x=(OUTER_RADIUS + 2) / 2, z=HEIGHT - BOSS_HEIGHT)
s3d.join(part, bar)
s3d.hole(part, LID_FIX_HOLE_DIAMETER, depth=LID_FIX_HOLE_DEPTH, on=s3d.ring(LID_FIX_HOLE_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2, start=LID_FIX_HOLE_ANGLE_OFFSET))
s3d.chamfer(part, CHAMFER, edges="top")