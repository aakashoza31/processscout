import sand3d as s3d
import math
HALF_WIDTH = 10
DEPTH = 10
DRAFT_ANGLE = 3
FILLET_RADIUS = 2
BEVEL_SEGMENTS = 8
block = s3d.extrude("Tapered square block", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH), DEPTH, taper=DRAFT_ANGLE)
s3d.fillet(block, FILLET_RADIUS, edges="top")