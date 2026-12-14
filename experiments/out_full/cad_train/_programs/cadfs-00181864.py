import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 100.0
PLATE_THICKNESS = 2.0
CORNER_RADIUS = 10.0
WINDOW_WIDTH = 46.0
WINDOW_HEIGHT = 16.0
BOSS_RADIUS = 1.9
BOSS_HEIGHT = 4.0
BOSS_OFFSET = 44.0
EDGE_FILLET = 0.6

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(s3d.box("window cutter", WINDOW_WIDTH, WINDOW_HEIGHT, PLATE_THICKNESS * 3), z=PLATE_THICKNESS / 2 - PLATE_THICKNESS * 1.5))
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, s3d.at(boss, on=s3d.grid(2, 2, BOSS_OFFSET * 2, BOSS_OFFSET * 2)))
s3d.fillet(plate, EDGE_FILLET, edges="all")