import sand3d as s3d

OUTER_RADIUS = 28.5
BOSS_RADIUS = 11.35
BASE_DEPTH = 6.35
BOSS_HEIGHT = 3.81
HOLE_RADIUS_1 = 1.24
HOLE_RADIUS_2 = 1.26
HOLE_RADIUS_3 = 1.58
HOLE_RADIUS_4 = 1.18
HOLE_RADIUS_5 = 1.57

# Peripheral hole locations relative to the flange centre, in millimetres.
HOLE_CENTRES = [(-13.98, 21.64), (16.26, 19.98), (24.02, -9.29), (-1.41, -25.72), (-24.90, -6.61)]

part = s3d.extrude("Flange", s3d.circle(2 * OUTER_RADIUS), BASE_DEPTH)
boss = s3d.at(s3d.extrude("Boss", s3d.circle(2 * BOSS_RADIUS), BOSS_HEIGHT), z=BASE_DEPTH)
s3d.join(part, boss)
s3d.hole(part, 2 * HOLE_RADIUS_1, on=[HOLE_CENTRES[0]])
s3d.hole(part, 2 * HOLE_RADIUS_2, on=[HOLE_CENTRES[1]])
s3d.hole(part, 2 * HOLE_RADIUS_3, on=[HOLE_CENTRES[2]])
s3d.hole(part, 2 * HOLE_RADIUS_4, on=[HOLE_CENTRES[3]])
s3d.hole(part, 2 * HOLE_RADIUS_5, on=[HOLE_CENTRES[4]])