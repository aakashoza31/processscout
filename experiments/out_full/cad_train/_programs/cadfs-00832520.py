import sand3d as s3d
import math
SIDE_LENGTH = 120
EXTRUSION_DEPTH = 140
OFFSET_DISTANCE = 25
DRAFT_ANGLE = math.degrees(math.radians(8))
top_side_length = SIDE_LENGTH - 2 * EXTRUSION_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
part = s3d.extrude("DraftedExtrusion", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), EXTRUSION_DEPTH, taper=DRAFT_ANGLE)
