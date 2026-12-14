import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 4.0
CORNER_RADIUS = 6.0
RIM_RADIUS = 1.5
BOSS_RADIUS = 10.0
BOSS_X = -15.0
BOSS_HEIGHT = 25.0
BLOCK_WIDTH = 20.0
BLOCK_DEPTH = 2.0 * 8.92
BLOCK_HEIGHT = 25.0
BLOCK_CENTER_X = 15.0

plate = s3d.extrude("Plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_RADIUS), BASE_THICKNESS)
s3d.fillet(plate, RIM_RADIUS, edges="top")
boss = s3d.at(s3d.cylinder("Circular boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=BOSS_X, z=BASE_THICKNESS)
block = s3d.at(s3d.extrude("Rotated block", s3d.rect(BLOCK_WIDTH, BLOCK_DEPTH), BLOCK_HEIGHT), x=BLOCK_CENTER_X, z=BASE_THICKNESS, rz=45.0)
s3d.join(plate, boss, block)