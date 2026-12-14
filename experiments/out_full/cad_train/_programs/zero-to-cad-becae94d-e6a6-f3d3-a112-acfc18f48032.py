import sand3d as s3d
import math

LID_SIZE = 80.0
LID_THICKNESS = 5.0
DRAFT_ANGLE = 1.0
FILLET_RADIUS = 0.5

lid = s3d.extrude("lid", s3d.rect(LID_SIZE, LID_SIZE), LID_THICKNESS, taper=DRAFT_ANGLE)
s3d.fillet(lid, FILLET_RADIUS, edges="top bottom")