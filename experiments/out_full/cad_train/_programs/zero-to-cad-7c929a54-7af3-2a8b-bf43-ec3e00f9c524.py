import sand3d as s3d
import math

PLATE_RADIUS = 40.0
PLATE_THICKNESS = 5.0
CUT_WIDTH = 4.0
CUT_DEPTH = PLATE_THICKNESS
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 3.0
DRILL_DIAMETER = 3.0
OUTER_CHAMFER = 0.5

plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
notch_profile = s3d.poly([(PLATE_RADIUS - CUT_WIDTH, 0), (PLATE_RADIUS, 0), s3d.arc(center=(PLATE_RADIUS, CUT_WIDTH), r=CUT_WIDTH, start=-90, end=180), (PLATE_RADIUS - CUT_WIDTH, CUT_WIDTH)])
notch = s3d.extrude("PeripheralCut", notch_profile, 3 * PLATE_THICKNESS, both=True)
s3d.cut(plate, notch)
s3d.hole(plate, DRILL_DIAMETER, csk=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(plate, OUTER_CHAMFER, edges="cut")