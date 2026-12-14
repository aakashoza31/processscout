import sand3d as s3d
import math

APOTHEM = 11.38
HALF_VERTEX_X = 6.57
VERTEX_X = 13.14
MAIN_DEPTH = 150.0
OFFSET_DISTANCE = 25.0
DRAFT_DEPTH = 12.5
DRAFT_ANGLE = 30.0

DRAFT_EXPANSION = DRAFT_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
DRAFT_DIAMETER = 2 * (VERTEX_X + DRAFT_EXPANSION)

main = s3d.at(s3d.extrude("HexagonalDraftedSolid", s3d.polygon(6, 2 * VERTEX_X), MAIN_DEPTH), z=DRAFT_DEPTH)
draft = s3d.extrude("draft", s3d.polygon(6, DRAFT_DIAMETER), DRAFT_DEPTH, taper=DRAFT_ANGLE)
s3d.join(main, draft)