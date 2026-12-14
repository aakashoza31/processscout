import sand3d as s3d
import math

GEAR_HEIGHT = 12.0
GEAR_OUTER_DIA = 60.0
TOOTH_COUNT = 20
TOOTH_WIDTH = (math.pi * GEAR_OUTER_DIA) / TOOTH_COUNT * 0.6
TOOTH_DEPTH = 4.0
BEARING_DIA = 20.0
CHAMFER_LEN = 0.5

gear = s3d.cylinder("Gear", GEAR_OUTER_DIA, GEAR_HEIGHT)
teeth = s3d.at(s3d.box("tooth", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_HEIGHT), on=s3d.ring(TOOTH_COUNT, GEAR_OUTER_DIA / 2), z=GEAR_HEIGHT)
s3d.join(gear, teeth)
s3d.hole(gear, BEARING_DIA)
s3d.chamfer(gear, CHAMFER_LEN, angle=30)
