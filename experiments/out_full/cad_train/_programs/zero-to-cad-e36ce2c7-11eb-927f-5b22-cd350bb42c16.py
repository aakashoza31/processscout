import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 12.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
POCKET_DIAMETER = 20.0
POCKET_DEPTH = 8.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
cavity = s3d.at(s3d.box("Interior cavity", BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS, BASE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
pocket = s3d.at(s3d.cylinder("Pocket cutter", POCKET_DIAMETER, POCKET_DEPTH + WALL_THICKNESS), x=BASE_LENGTH / 2 - POCKET_DEPTH / 2, y=0, z=BASE_THICKNESS / 2, ry=90)
s3d.cut(base, pocket)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=45)