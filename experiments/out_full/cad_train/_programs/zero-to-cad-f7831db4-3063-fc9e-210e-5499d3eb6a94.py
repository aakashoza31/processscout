import sand3d as s3d
import math

BASE_WIDTH = 70
BASE_HEIGHT = 30
TOP_WIDTH = 80
TOP_HEIGHT = 40
BODY_LENGTH = 50
RIB_WIDTH = 10
RIB_HEIGHT = 20
RIB_OFFSET = 5
HOLE_DIAMETER = 6
HOLE_SPACING = 12
CHAMFER_DIST = 1

body = s3d.extrude("Loft", s3d.rect(BASE_WIDTH, BASE_HEIGHT), BODY_LENGTH, taper=-math.degrees(math.atan((TOP_WIDTH - BASE_WIDTH) / (2 * BODY_LENGTH))))
s3d.chamfer(body, CHAMFER_DIST, angle=1)
