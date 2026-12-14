import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
TAPER_HEIGHT = 30.0
TOP_LENGTH = 68.0
TOP_WIDTH = 28.0
HOLDER_WALL_THICKNESS = 3.0
HOLDER_CURVE_RADIUS = 10.0

base = s3d.box("result", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
taper_angle = math.degrees(math.atan((BASE_LENGTH - TOP_LENGTH) / (2 * TAPER_HEIGHT)))
taper = s3d.extrude("taper", s3d.rect(BASE_LENGTH, BASE_WIDTH), TAPER_HEIGHT, taper=taper_angle)
taper = s3d.at(taper, z=BASE_THICKNESS / 2)
s3d.join(base, taper)
holder = s3d.cylinder("holder", 2 * HOLDER_CURVE_RADIUS, HOLDER_WALL_THICKNESS)
holder = s3d.at(holder, z=BASE_THICKNESS / 2 + TAPER_HEIGHT)
s3d.join(base, holder)
