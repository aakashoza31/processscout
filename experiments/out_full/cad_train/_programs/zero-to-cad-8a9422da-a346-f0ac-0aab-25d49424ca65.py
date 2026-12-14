import sand3d as s3d
import math
OVERALL_DIAMETER = 80.0
SEAT_HEIGHT = 20.0
BEARING_DIAMETER = 30.0
BEARING_CLEARANCE = 2.0
GEAR_TOOTH_COUNT = 12
GEAR_TOOTH_HEIGHT = 5.0
SPLIT_GROOVE_WIDTH = 2.0
SPLIT_GROOVE_DEPTH = SEAT_HEIGHT / 2
PIN_DIAMETER = 5.0
CHAMFER_SIZE = 0.5
TOOTH_OVERLAP = 1.0
outer_radius = OVERALL_DIAMETER / 2
tooth_width = 2 * math.pi * outer_radius / GEAR_TOOTH_COUNT * 0.6
tooth_center = outer_radius - TOOTH_OVERLAP + GEAR_TOOTH_HEIGHT / 2
base = s3d.extrude("Seat", s3d.circle(OVERALL_DIAMETER), SEAT_HEIGHT)
s3d.hole(base, BEARING_DIAMETER + BEARING_CLEARANCE)
tooth = s3d.extrude("tooth", s3d.rect(GEAR_TOOTH_HEIGHT, tooth_width), SEAT_HEIGHT)
teeth = s3d.at(tooth, on=s3d.ring(GEAR_TOOTH_COUNT, tooth_center))
s3d.join(base, teeth)
groove = s3d.at(s3d.box("SplitGrooveCutter", SPLIT_GROOVE_WIDTH, SEAT_HEIGHT, SPLIT_GROOVE_DEPTH), x=outer_radius - SPLIT_GROOVE_DEPTH / 2)
s3d.cut(base, groove)