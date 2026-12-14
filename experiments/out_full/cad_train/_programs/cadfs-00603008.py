import sand3d as s3d
import math

CIRCLE_RADIUS = 50
EXTRUSION_DEPTH = 125
OFFSET_DISTANCE = 25
DRAFT_ANGLE = 10
SEGMENT_COUNT = 128

base = s3d.extrude("DraftedExtrusion", s3d.circle(2 * CIRCLE_RADIUS), EXTRUSION_DEPTH, taper=DRAFT_ANGLE)
s3d.at(base, z=OFFSET_DISTANCE)