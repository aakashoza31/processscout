import sand3d as s3d

PLATE_LENGTH = 57.15
PLATE_HEIGHT = 19.05
PLATE_THICKNESS = 3.048
BOSS_RADIUS = 5.461
BOSS_HEIGHT = 4.572

# Boss centres and their individual bore radii, relative to the centred plate.
BOSS_CENTRES = [(13.335, 1.651), (-11.557, 1.651)]
BORE_RADII = [3.12, 3.18]

plate = s3d.box("plate", PLATE_LENGTH, PLATE_HEIGHT, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_CENTRES[0][0], y=BOSS_CENTRES[0][1], z=PLATE_THICKNESS)
boss2 = s3d.at(s3d.cylinder("boss2", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_CENTRES[1][0], y=BOSS_CENTRES[1][1], z=PLATE_THICKNESS)
s3d.join(plate, boss, boss2)
s3d.hole(plate, BORE_RADII[0] * 2, on=BOSS_CENTRES[0])
s3d.hole(plate, BORE_RADII[1] * 2, on=BOSS_CENTRES[1])