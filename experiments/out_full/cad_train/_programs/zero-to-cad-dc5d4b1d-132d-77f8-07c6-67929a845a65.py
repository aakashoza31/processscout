import sand3d as s3d
import math

SPACER_LENGTH = 80.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 20.0
TOP_WIDTH = 30.0
TOP_HEIGHT = 10.0
OUTER_CHAMFER = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
D_RECESS_RADIUS = 12.0

TAPER_ANGLE = math.degrees(math.atan((OUTER_WIDTH - TOP_WIDTH) / (2 * SPACER_LENGTH)))
body = s3d.extrude("SpacerBody", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), SPACER_LENGTH, taper=TAPER_ANGLE)
s3d.chamfer(body, OUTER_CHAMFER)
recess = s3d.cylinder("RecessCylinder", D_RECESS_RADIUS * 2, (SPACER_LENGTH + 2) / 2)
clip = s3d.at(s3d.box("RecessClip", D_RECESS_RADIUS * 2, D_RECESS_RADIUS * 2, (SPACER_LENGTH + 2) / 2), x=D_RECESS_RADIUS)
s3d.intersect(recess, clip)
s3d.cut(body, recess)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))