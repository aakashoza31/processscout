import sand3d as s3d
BASE_RADIUS = 11.0
BASE_DEPTH = 3.2
EDGE_FILLET_RADIUS = 2.0
BOSS_RADIUS = 3.85
BOSS_HEIGHT = 6.3
BOSS_LOWER_DEPTH = 1.0
LETTER_HEIGHT = 0.4
LETTER_SIZE = 3.25
LETTER_DEPTH = 0.4
LETTER_BEVEL = 0.03
base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_DEPTH)
s3d.fillet(base, EDGE_FILLET_RADIUS, edges="top bottom")
boss = s3d.at(s3d.cylinder("Central boss", BOSS_RADIUS * 2, BOSS_HEIGHT + BOSS_LOWER_DEPTH), z=BASE_DEPTH - BOSS_LOWER_DEPTH)
s3d.fillet(boss, min(EDGE_FILLET_RADIUS / 2, BOSS_HEIGHT / 4), edges="top bottom")
s3d.join(base, boss)
letter = s3d.extrude("Layla", s3d.text("Layla", LETTER_SIZE), LETTER_DEPTH)
letter = s3d.at(letter, x=0, y=-1.0, z=BASE_DEPTH)
s3d.join(base, letter)