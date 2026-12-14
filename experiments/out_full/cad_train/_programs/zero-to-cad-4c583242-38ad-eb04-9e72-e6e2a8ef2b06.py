import sand3d as s3d

PLATE_SIZE = 80.0
PLATE_THICKNESS = 6.0
BOSS_SIZE = 30.0
BOSS_HEIGHT = 12.0
SHELL_THICKNESS = 2.0
HOLE_DIAMETER = 10.0
CHAMFER_SIZE = 0.5

plate = s3d.box("plate", PLATE_SIZE, PLATE_SIZE, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
boss = s3d.at(s3d.box("boss", BOSS_SIZE, BOSS_SIZE, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
cavity = s3d.at(s3d.box("boss cavity", BOSS_SIZE - 2 * SHELL_THICKNESS, BOSS_SIZE - 2 * SHELL_THICKNESS, BOSS_HEIGHT + 2), z=PLATE_THICKNESS + BOSS_HEIGHT / 2)
s3d.cut(plate, cavity)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")