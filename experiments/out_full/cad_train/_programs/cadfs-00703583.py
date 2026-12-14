import sand3d as s3d
import math

WIDTH = 90.0
HOLLOW = WIDTH - 8.0
PANEL_DEPTH = 1.0
OUTER_HEIGHT = math.sqrt(WIDTH * WIDTH / 2.0)

pyramid = s3d.extrude("Pyramid", s3d.rect(WIDTH, WIDTH), OUTER_HEIGHT, taper=math.degrees(math.atan((WIDTH / 2.0) / OUTER_HEIGHT)))