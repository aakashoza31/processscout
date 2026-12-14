import sand3d as s3d
import math

OUTER_DIAMETER = 90.0
PLATE_THICKNESS = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
SHAFT_DIAMETER = 8.0
HEAD_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_RADIUS = 30.0
FILLET_RADIUS = 0.5

plate = s3d.cylinder("base plate", OUTER_DIAMETER, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, SHAFT_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_RADIUS))
s3d.fillet(plate, FILLET_RADIUS, edges="top")