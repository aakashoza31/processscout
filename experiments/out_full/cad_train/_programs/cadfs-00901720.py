import sand3d as s3d

DISC_RADIUS = 50.0
DISC_THICKNESS = 7.0
OUTER_CHAMFER_WIDTH = 2.5
BORE_RADIUS = 10.0
BOSS_RADIUS_FRONT = 15.0
BOSS_RADIUS_BACK = 15.01
BOSS_HEIGHT = 1.0
BOSS_EDGE_FILLET = 0.1

plate = s3d.cylinder("Plate", 2 * DISC_RADIUS, DISC_THICKNESS)
s3d.chamfer(plate, OUTER_CHAMFER_WIDTH, angle=30)
front_boss = s3d.at(s3d.cylinder("Front boss", 2 * BOSS_RADIUS_FRONT, BOSS_HEIGHT), z=DISC_THICKNESS)
back_boss = s3d.at(s3d.cylinder("Back boss", 2 * BOSS_RADIUS_BACK, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(plate, front_boss, back_boss)
s3d.hole(plate, 2 * BORE_RADIUS)
s3d.fillet(plate, BOSS_EDGE_FILLET, edges="top bottom")