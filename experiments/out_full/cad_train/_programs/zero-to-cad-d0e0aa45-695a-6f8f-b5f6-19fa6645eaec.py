import sand3d as s3d
OUTER_DIAMETER = 80.0
WIDTH = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
GROOVE_ANGLE = 120.0
GROOVE_DEPTH = 4.0
CLEARANCE_HOLE_DIAMETER = 6.0

pulley = s3d.cylinder("Pulley", OUTER_DIAMETER, WIDTH)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=WIDTH - BOSS_HEIGHT)
s3d.join(pulley, boss)
groove = s3d.revolve("V groove cutter", [(OUTER_DIAMETER / 2, -WIDTH / 2), (OUTER_DIAMETER / 2 - GROOVE_DEPTH, 0), (OUTER_DIAMETER / 2, WIDTH / 2)])
s3d.cut(pulley, s3d.at(groove, rx=90))
s3d.hole(pulley, CLEARANCE_HOLE_DIAMETER)