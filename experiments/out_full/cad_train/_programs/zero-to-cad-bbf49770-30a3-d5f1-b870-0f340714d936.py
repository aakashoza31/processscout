import sand3d as s3d
import math

GEAR_OUTER_DIAMETER = 80.0
GEAR_THICKNESS = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 6.0
NUM_TEETH = 20
TOOTH_DEPTH = 5.0
TOOTH_WIDTH = (math.pi * GEAR_OUTER_DIAMETER) / NUM_TEETH * 0.5
SHAFT_DIAMETER = 10.0
CHAMFER_SIZE = 0.5

gear = s3d.cylinder("gear", GEAR_OUTER_DIAMETER, GEAR_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=GEAR_THICKNESS)
s3d.join(gear, boss)
tooth_cut = s3d.box("tooth_cut", TOOTH_WIDTH, TOOTH_DEPTH * 2, GEAR_THICKNESS + 2)
tooth_cuts = s3d.at(tooth_cut, on=s3d.ring(NUM_TEETH, GEAR_OUTER_DIAMETER / 2 - TOOTH_DEPTH / 2), z=GEAR_THICKNESS / 2)
s3d.cut(gear, tooth_cuts)
s3d.chamfer(gear, CHAMFER_SIZE, angle=30.0)
s3d.hole(gear, SHAFT_DIAMETER, depth=GEAR_THICKNESS + BOSS_HEIGHT + 2, on=(0, 0))