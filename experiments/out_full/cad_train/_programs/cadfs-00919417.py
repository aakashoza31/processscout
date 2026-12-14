import sand3d as s3d
import math

OUTER_WIDTH = 20.0
OUTER_DEPTH = 20.0
EXTRUSION_DEPTH = 20.0
DRAFT_ANGLE = 3.0
HOLE_X_MIN = 2.21
HOLE_X_MAX = -6.55
HOLE_Y_MIN = 8.93 - OUTER_WIDTH / 2.0
HOLE_Y_MAX = 17.61 - OUTER_WIDTH / 2.0

outer_draft = EXTRUSION_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
outer = s3d.extrude("DraftedBlockWithThroughHole", s3d.rect(OUTER_WIDTH - 2 * outer_draft, OUTER_DEPTH - 2 * outer_draft), EXTRUSION_DEPTH, taper=-DRAFT_ANGLE)
hole_width = max(HOLE_X_MIN, HOLE_X_MAX) - min(HOLE_X_MIN, HOLE_X_MAX)
hole_depth = max(HOLE_Y_MIN, HOLE_Y_MAX) - min(HOLE_Y_MIN, HOLE_Y_MAX)
hole_x = (HOLE_X_MIN + HOLE_X_MAX) / 2.0
hole_y = (HOLE_Y_MIN + HOLE_Y_MAX) / 2.0
opening = s3d.extrude("opening", s3d.rect(hole_width - 2 * outer_draft, hole_depth - 2 * outer_draft), EXTRUSION_DEPTH, taper=-DRAFT_ANGLE)
s3d.at(opening, x=hole_x, y=hole_y)
s3d.cut(outer, opening)