import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
BOSS_DIA = 30.0
BOSS_EXTRA_HEIGHT = 10.0
TAP_DIA = 8.5
HOLE_OFFSET = 30.0
CHAMFER_SIZE = 0.8

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, TAP_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_EXTRA_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
s3d.join(plate, boss)