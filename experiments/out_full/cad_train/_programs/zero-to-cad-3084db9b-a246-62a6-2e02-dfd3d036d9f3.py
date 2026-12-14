import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 35.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
BEVEL_ANGLE = 30.0

plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top bottom")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all", angle=BEVEL_ANGLE)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=0, angle=360))