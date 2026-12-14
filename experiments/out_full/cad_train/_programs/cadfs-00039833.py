import sand3d as s3d
import math

BODY_WIDTH = 132.02
BODY_HEIGHT = 123.53
EXTRUSION_DEPTH = 127
HOLE_DIAMETER = 50.8
DRAFT_ANGLE = 3
DRAFT_OFFSET = EXTRUSION_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
END_WIDTH = BODY_WIDTH - 2 * DRAFT_OFFSET
END_HEIGHT = BODY_HEIGHT - 2 * DRAFT_OFFSET

lower = s3d.extrude("LowerDraft", s3d.rect(END_WIDTH, END_HEIGHT), EXTRUSION_DEPTH, taper=-DRAFT_ANGLE)
upper = s3d.at(s3d.extrude("UpperDraft", s3d.rect(BODY_WIDTH, BODY_HEIGHT), EXTRUSION_DEPTH, taper=DRAFT_ANGLE), z=EXTRUSION_DEPTH)
body = s3d.join(lower, upper)
s3d.hole(body, HOLE_DIAMETER)
