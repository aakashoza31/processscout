import sand3d as s3d
PLATE_LENGTH = 127.0
PLATE_HEIGHT = 50.8
PLATE_THICKNESS = 12.7
BOSS_OUTER_RADIUS = 12.7
BOSS_INNER_RADIUS = BOSS_OUTER_RADIUS / 2
PLATE_EDGE_RADIUS = 5.08
BOSS_EDGE_RADIUS = 2.54
BOSS_COUNT = 2
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_HEIGHT), PLATE_THICKNESS)
plate = s3d.at(plate, y=-PLATE_HEIGHT / 8)
s3d.fillet(plate, PLATE_EDGE_RADIUS, edges="all")
boss = s3d.cylinder("boss", BOSS_OUTER_RADIUS * 2, PLATE_THICKNESS)
s3d.fillet(boss, BOSS_EDGE_RADIUS, edges="all")
frames = s3d.grid(BOSS_COUNT, 1, PLATE_LENGTH).move(y=PLATE_HEIGHT * 3 / 8)
bosses = s3d.at(boss, on=frames)
s3d.join(plate, bosses)
s3d.hole(plate, BOSS_INNER_RADIUS * 2, on=frames)