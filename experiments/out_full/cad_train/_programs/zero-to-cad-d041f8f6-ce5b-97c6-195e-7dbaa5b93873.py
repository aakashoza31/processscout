import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_LENGTH = 50.0
PLATE_THICKNESS = 6.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 10.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
HOLE_EDGE_DISTANCE = 8.0
HOLE_PATTERN_COUNT = 8
PATTERN_RADIUS = min(PLATE_WIDTH, PLATE_LENGTH) / 2 - HOLE_EDGE_DISTANCE

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)
rib_length = PLATE_LENGTH - 10
rib_one = s3d.at(s3d.box("long underside rib", RIB_WIDTH, rib_length, RIB_THICKNESS), z=-RIB_THICKNESS)
rib_cross_length = PLATE_WIDTH - 10
rib_two = s3d.at(s3d.box("cross underside rib", rib_cross_length, RIB_WIDTH, RIB_THICKNESS), z=-2 * RIB_THICKNESS)
s3d.join(plate, rib_one, rib_two)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, PATTERN_RADIUS), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))