import sand3d as s3d
import math

GEAR_RADIUS = 45.0
GEAR_THICKNESS = 10.0
TOOTH_COUNT = 24
TOOTH_DEPTH = 5.0
TOOTH_WIDTH = (2 * math.pi * GEAR_RADIUS / TOOTH_COUNT) * 0.6
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 4.0
INSERT_HOLE_DIA = 5.0
INSERT_ROWS = 2
INSERT_COLS = 3
INSERT_SPACING_X = 20.0
INSERT_SPACING_Y = 15.0
CHAMFER_SIZE = 1.0

gear = s3d.cylinder("Gear", 2 * GEAR_RADIUS, GEAR_THICKNESS)
s3d.chamfer(gear, CHAMFER_SIZE, edges="top bottom", angle=30)
tooth = s3d.box("Tooth", TOOTH_WIDTH, 2 * TOOTH_DEPTH, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, GEAR_RADIUS))
s3d.join(gear, teeth)
s3d.pocket(gear, s3d.circle(BEARING_DIAMETER), depth=BEARING_DEPTH, on=gear.face("top"))
s3d.hole(gear, INSERT_HOLE_DIA, on=s3d.grid(INSERT_COLS, INSERT_ROWS, INSERT_SPACING_X, INSERT_SPACING_Y))