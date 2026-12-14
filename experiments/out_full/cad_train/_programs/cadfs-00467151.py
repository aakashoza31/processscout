import sand3d as s3d
import math

BASE_RADIUS = 5.0
TOOTH_HALF_WIDTH = 1.0
EXTRUSION_DEPTH = 4.0
TOOTH_COUNT = 12

BASE_Y = math.sqrt(BASE_RADIUS ** 2 - TOOTH_HALF_WIDTH ** 2)
TOOTH_RADIUS = math.sqrt(35.0)
TOOTH_PITCH = 360.0 / TOOTH_COUNT

gear = s3d.cylinder("Gear", 2 * BASE_RADIUS, EXTRUSION_DEPTH)
tooth = s3d.extrude("tooth", s3d.poly([
    (-TOOTH_HALF_WIDTH, BASE_Y),
    (0, TOOTH_RADIUS),
    (TOOTH_HALF_WIDTH, BASE_Y),
]), EXTRUSION_DEPTH)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0, start=90))
s3d.join(gear, teeth)
