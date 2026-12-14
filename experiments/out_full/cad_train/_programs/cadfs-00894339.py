import sand3d as s3d
import math

HALF_WIDTH = 50.09
HALF_DEPTH = 46.19
BLOCK_HEIGHT = 311.15
CONE_RADIUS_AT_BASE = 31.35
DRAFT_ANGLE = 23.0
CONE_RADIUS_AT_TOP = CONE_RADIUS_AT_BASE + BLOCK_HEIGHT * math.tan(math.radians(DRAFT_ANGLE))

block = s3d.box("RectangularBody", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BLOCK_HEIGHT)
cone = s3d.extrude("DraftedCircularExtrusion", s3d.circle(2 * CONE_RADIUS_AT_BASE), BLOCK_HEIGHT, taper=-DRAFT_ANGLE, on=s3d.Frame((0, 0, BLOCK_HEIGHT)))