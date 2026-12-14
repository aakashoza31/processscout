import sand3d as s3d
import math

BASE_SIDE = 50.8
DEPTH = 50.8
DRAFT_ANGLE = 26.75

s3d.extrude("DraftedSquareExtrusion", s3d.rect(BASE_SIDE, BASE_SIDE), DEPTH, taper=DRAFT_ANGLE)