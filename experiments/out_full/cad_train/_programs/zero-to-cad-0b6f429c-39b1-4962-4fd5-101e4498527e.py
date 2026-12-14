import sand3d as s3d
import math

LENGTH_X = 80.0
LENGTH_Y = 60.0
LEG_WIDTH = 20.0
THICKNESS = 15.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 8.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 8.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
SMALL_HOLE_DIA = 3.0
HOLE_SPACING = 12.0

base = s3d.extrude("Base", s3d.rect(LENGTH_X, LENGTH_Y), THICKNESS)
cutout = s3d.at(s3d.extrude("Cutout", s3d.rect(LENGTH_X - LEG_WIDTH, LENGTH_Y - LEG_WIDTH), 3 * THICKNESS), x=LEG_WIDTH / 2, y=LEG_WIDTH / 2, z=-THICKNESS)
s3d.cut(base, cutout)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=20)
hole_x = -LENGTH_X / 2 + LEG_WIDTH / 2
sink_angle = math.degrees(2 * math.atan((COUNTERBORE_DIAMETER - HOLE_DIAMETER) / (2 * COUNTERBORE_DEPTH)))
s3d.hole(base, HOLE_DIAMETER, on=(hole_x, 0), csk=(COUNTERBORE_DIAMETER, sink_angle))
s3d.hole(base, SMALL_HOLE_DIA, on=[(hole_x, -4), (hole_x, 8), (hole_x, 20)])
s3d.fillet(base, FILLET_RADIUS, edges="all")