import sand3d as s3d
import math
TEETH = 26
GEAR_HEIGHT = 30.0
ROOT_RADIUS = 20.0
TOOTH_DEPTH = 5.0
OUTER_RADIUS = ROOT_RADIUS + TOOTH_DEPTH
FLANGE_THICKNESS = 8.0
FLANGE_RADIUS = 40.0
BOLT_HOLE_DIA = 4.0
BOLT_PATTERN_RADIUS = 30.0
BOLT_COUNT = 4
CHAMFER_SIZE = 1.0
TOOTH_WIDTH = (2 * math.pi * OUTER_RADIUS) / TEETH * 0.6
body = s3d.at(s3d.cone("gear body", ROOT_RADIUS * 2, GEAR_HEIGHT, d2=OUTER_RADIUS * 2), z=FLANGE_THICKNESS / 2)
flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
body = s3d.join(body, flange)
tooth = s3d.box("tooth", TOOTH_WIDTH, GEAR_HEIGHT, TOOTH_DEPTH)
teeth = s3d.at(tooth, on=s3d.ring(TEETH, OUTER_RADIUS + TOOTH_DEPTH / 2), z=FLANGE_THICKNESS / 2)
body = s3d.join(body, teeth)
body = s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
s3d.hole(body, BOLT_HOLE_DIA, on=s3d.ring(BOLT_COUNT, BOLT_PATTERN_RADIUS))