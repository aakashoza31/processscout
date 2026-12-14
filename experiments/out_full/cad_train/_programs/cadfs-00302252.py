import sand3d as s3d
import math

RADIUS = 0.5
DEPTH = 25
DRAFT_ANGLE = 3

cone = s3d.cone("cone", 2 * RADIUS, DEPTH, d2=2 * (RADIUS + DEPTH * math.tan(math.radians(DRAFT_ANGLE))))