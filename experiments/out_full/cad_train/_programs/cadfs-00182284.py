import sand3d as s3d

PART_WIDTH = 58.57
PART_HEIGHT = 123.4
CORNER_RADIUS = 7.62
BODY_DEPTH = 6.1
EDGE_FILLET_RADIUS = 6.096
BOSS_X = -4.63
BOSS_Y = 53.75
BOSS_RADIUS = 4.18
BOSS_HEIGHT = 0.60

body = s3d.extrude("RoundedBody", s3d.rect(PART_WIDTH, PART_HEIGHT, r=CORNER_RADIUS), BODY_DEPTH)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="top bottom")
boss = s3d.at(s3d.cylinder("FrontBoss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=BOSS_X, y=BOSS_Y, z=BODY_DEPTH - 0.05)
s3d.join(body, boss)