import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 70.0
LENGTH = 60.0
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2.0
RELIEF_DEPTH = 5.0
RELIEF_WIDTH = 30.0
RELIEF_LENGTH = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
BOSS_OFFSET = 5.0
CHAMFER_SIZE = 2.0
body = s3d.cylinder("body", OUTER_DIAMETER, LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, angle=30.0)
cavity_height = LENGTH - 2.0 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("cavity", INNER_DIAMETER, cavity_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
relief = s3d.at(s3d.box("relief", RELIEF_WIDTH, RELIEF_LENGTH, RELIEF_DEPTH), x=OUTER_DIAMETER / 2.0 - RELIEF_DEPTH / 2.0, z=LENGTH / 2.0 - RELIEF_DEPTH / 2.0)
s3d.cut(body, relief)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BOSS_OFFSET)
s3d.join(body, boss)