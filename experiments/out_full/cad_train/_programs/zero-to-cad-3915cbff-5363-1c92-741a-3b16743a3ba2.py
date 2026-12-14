import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 4.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
CAVITY_LENGTH = 40.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 2.0
SPRUE_HOLE_DIAMETER = 5.0
EDGE_CHAMFER = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
notches = s3d.at(s3d.box("Notch cutter", NOTCH_DEPTH, NOTCH_WIDTH, NOTCH_DEPTH), x=PLATE_LENGTH / 2 - NOTCH_DEPTH / 2, z=PLATE_THICKNESS / 2 - NOTCH_DEPTH / 2)
other_notch = s3d.transform(s3d.copy(notches), mirror="x")
s3d.cut(plate, notches, other_notch)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
cavity = s3d.at(s3d.box("Cavity cutter", CAVITY_LENGTH, CAVITY_WIDTH, CAVITY_DEPTH), z=PLATE_THICKNESS + BOSS_HEIGHT - CAVITY_DEPTH)
s3d.cut(plate, cavity)
s3d.hole(plate, SPRUE_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH / 2, PLATE_WIDTH / 2))
s3d.chamfer(plate, EDGE_CHAMFER, edges="all", angle=math.degrees(0.5))