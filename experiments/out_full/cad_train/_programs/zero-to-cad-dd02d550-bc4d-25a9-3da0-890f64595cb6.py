import sand3d as s3d
import math

BODY_WIDTH = 80.0
BODY_DEPTH = 30.0
BODY_HEIGHT = 8.0
TONGUE_LENGTH = 30.0
TONGUE_WIDTH = 10.0
PIVOT_DIAMETER = 4.0
PIVOT_CLEARANCE = 0.4
SCREW_HOLE_X = 20.0
SCREW_HOLE_Y = 15.0
SCREW_HOLE_DIAMETER = 3.0
SCREW_CSK_DIAMETER = 6.0
SCREW_CSK_ANGLE = 82.0
CHAMFER = 0.5
FILLET_RADIUS = 2.0
RIB_THICKNESS = 1.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(BODY_WIDTH, BODY_DEPTH), BODY_HEIGHT), z=-BODY_HEIGHT / 2)
tongue = s3d.at(s3d.extrude("tongue", s3d.rect(TONGUE_LENGTH, TONGUE_WIDTH), BODY_HEIGHT), y=BODY_DEPTH / 2 + TONGUE_WIDTH / 2)
s3d.join(plate, tongue)
s3d.chamfer(plate, CHAMFER, edges="bottom")
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.hole(plate, PIVOT_DIAMETER + PIVOT_CLEARANCE)
screw_x = SCREW_HOLE_X - BODY_WIDTH / 2
screw_y = SCREW_HOLE_Y - BODY_DEPTH / 2
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=(screw_x, screw_y), csk=(SCREW_CSK_DIAMETER, SCREW_CSK_ANGLE))
rib = s3d.at(s3d.extrude("rib", s3d.rect(BODY_WIDTH * 0.8, BODY_DEPTH * 0.2), RIB_THICKNESS), z=-BODY_HEIGHT / 2)
s3d.join(plate, rib)