import sand3d as s3d
BASE_LENGTH = 24.0
BASE_WIDTH = 7.0
BASE_THICKNESS = 1.0
BASE_CORNER_RADIUS = 1.0
BOSS_WIDTH = 3.7
BOSS_STRAIGHT_LENGTH = 5.9
BOSS_HEIGHT = 3.5
BOSS_TOP_FILLET = 0.3
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
boss_profile = s3d.slot(BOSS_STRAIGHT_LENGTH + BOSS_WIDTH, BOSS_WIDTH)
# Capsule midpoints, relative to the centred base; the two bosses are symmetric in X.
BOSS_LOCATIONS = [(-5.55, 0.35), (5.55, 0.35)]
boss_1 = s3d.at(s3d.extrude("boss 1", boss_profile, BOSS_HEIGHT), x=BOSS_LOCATIONS[0][0], y=BOSS_LOCATIONS[0][1], z=BASE_THICKNESS)
boss_2 = s3d.at(s3d.extrude("boss 2", boss_profile, BOSS_HEIGHT), x=BOSS_LOCATIONS[1][0], y=BOSS_LOCATIONS[1][1], z=BASE_THICKNESS)
s3d.join(base, boss_1, boss_2)
s3d.fillet(base, BOSS_TOP_FILLET, edges="top")