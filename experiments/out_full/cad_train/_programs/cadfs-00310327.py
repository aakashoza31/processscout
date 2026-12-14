import sand3d as s3d
import math

BASE_HALF_WIDTH = 300
BASE_WIDTH = 2 * BASE_HALF_WIDTH
APEX_HEIGHT = 500
SHELL_THICKNESS = 2.5
TAPER_ANGLE = math.degrees(math.atan(BASE_HALF_WIDTH / APEX_HEIGHT))

pyramid = s3d.extrude("Pyramid", s3d.rect(BASE_WIDTH, BASE_WIDTH), APEX_HEIGHT, taper=TAPER_ANGLE)