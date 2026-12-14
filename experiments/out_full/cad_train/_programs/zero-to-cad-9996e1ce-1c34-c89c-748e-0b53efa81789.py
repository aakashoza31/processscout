import sand3d as s3d
import math

GEAR_HEIGHT = 30.0
BASE_DIAMETER = 80.0
TIP_DIAMETER = 30.0
NUM_TEETH = 24
TOOTH_DEPTH = 5.0
CENTRAL_HOLE_DIAMETER = 12.0
CHAMFER_DISTANCE = 1.0

base_radius = BASE_DIAMETER / 2
tip_radius = TIP_DIAMETER / 2
mid_radius = base_radius + TOOTH_DEPTH / 2
pitch_angle = 2 * math.pi / NUM_TEETH
tooth_width = 2 * mid_radius * math.tan(pitch_angle / 2) * 0.8

gear = s3d.cone("Gear", BASE_DIAMETER, GEAR_HEIGHT, d2=TIP_DIAMETER)
tooth_cutter = s3d.box("tooth cutter", tooth_width, GEAR_HEIGHT, TOOTH_DEPTH)
tooth_cutters = s3d.at(tooth_cutter, on=s3d.ring(NUM_TEETH, mid_radius))
s3d.cut(gear, tooth_cutters)
s3d.hole(gear, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(gear, CHAMFER_DISTANCE, edges="all")