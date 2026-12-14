import sand3d as s3d
import math

GEAR_HEIGHT = 20.0
GEAR_OUTER_RADIUS = 30.0
HUB_RADIUS = 15.0
SPIRAL_WIDTH = 3.0
SPIRAL_TURNS = 3.0
TOOTH_DEPTH = 4.0
TOOTH_ANGLE_DEG = 20.0
CHAMFER_SIZE = 0.5
TOOTH_OVERLAP = 0.5

NUM_TEETH = int(360.0 / TOOTH_ANGLE_DEG)
TOOTH_WIDTH = (2 * math.pi * GEAR_OUTER_RADIUS) / NUM_TEETH * 0.8
TOOTH_CENTER_X = GEAR_OUTER_RADIUS + TOOTH_DEPTH / 2.0 - TOOTH_OVERLAP

body = s3d.cylinder("gear", 2 * GEAR_OUTER_RADIUS, GEAR_HEIGHT)
teeth = s3d.at(s3d.box("tooth", TOOTH_DEPTH, TOOTH_WIDTH, GEAR_HEIGHT), on=s3d.ring(NUM_TEETH, TOOTH_CENTER_X), z=-GEAR_HEIGHT / 2)
s3d.join(body, teeth)
cutter = s3d.at(s3d.box("diagonal_cut", CHAMFER_SIZE, GEAR_HEIGHT * 1.2, GEAR_HEIGHT), x=HUB_RADIUS * math.cos(math.radians(45)), y=HUB_RADIUS * math.sin(math.radians(45)), z=0, rz=45)
s3d.cut(body, cutter)
s3d.transform(body, z=GEAR_HEIGHT / 2)