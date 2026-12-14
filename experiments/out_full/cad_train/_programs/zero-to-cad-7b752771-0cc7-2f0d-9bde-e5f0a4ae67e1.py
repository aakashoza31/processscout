import sand3d as s3d
CHUTE_LENGTH = 80.0
OUTER_RADIUS_BASE = 10.0
OUTER_RADIUS_TOP = 30.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 3.0
BOSS_HEIGHT = 20.0
HOLE_DIAMETER = 4.0
HOLE_CENTER_Z = 30.0
INNER_RADIUS = OUTER_RADIUS_TOP - WALL_THICKNESS
# The outer and inner rim curves are circular runs through the source's measured midpoint.
OUTER_LIP = s3d.arc(center=(6.9, 64), r=28.095, start=-34.7, end=34.7)
INNER_LIP = s3d.arc(through=(23, 64), to=(OUTER_RADIUS_BASE - WALL_THICKNESS, CHUTE_LENGTH * 0.6))
chute_profile = s3d.poly([(OUTER_RADIUS_BASE, 0), (OUTER_RADIUS_TOP, CHUTE_LENGTH * 0.6), OUTER_LIP, (INNER_RADIUS, CHUTE_LENGTH), INNER_LIP, (OUTER_RADIUS_BASE - WALL_THICKNESS, 0)])
chute = s3d.revolve("Chute", chute_profile)
boss = s3d.at(s3d.cylinder("InnerBoss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=INNER_RADIUS - BOSS_RADIUS, z=HOLE_CENTER_Z)
s3d.join(chute, boss)
s3d.hole(chute, HOLE_DIAMETER, on=(OUTER_RADIUS_TOP - WALL_THICKNESS / 2, 0))