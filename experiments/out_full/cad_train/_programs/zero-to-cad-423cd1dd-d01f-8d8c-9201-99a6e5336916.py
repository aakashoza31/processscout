import sand3d as s3d
import math
MODULE = 4.0
TEETH = 20
BASE_RADIUS = MODULE * TEETH / 2.0
GEAR_THK = 5.0
TOOTH_WIDTH = math.pi * MODULE / 2.0 * 0.9
TOOTH_HEIGHT = MODULE * 1.5
base = s3d.cylinder("Gear", BASE_RADIUS * 2, GEAR_THK)
tooth = s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_THK)
teeth = s3d.at(tooth, on=s3d.ring(TEETH, BASE_RADIUS))
s3d.join(base, teeth)