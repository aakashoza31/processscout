import sand3d as s3d
import math

GEAR_HEIGHT = 30.0
CONE_ANGLE_DEG = 45.0
ROOT_RADIUS = 20.0
HOLE_DIAMETER = 6.0
TOOTH_DEPTH = 5.0
TOOTH_WIDTH_ANGLE_DEG = 12.0
CHAMFER_LEN = 1.0
TOOTH_COUNT = 4

outer_radius = ROOT_RADIUS + GEAR_HEIGHT * math.tan(math.radians(CONE_ANGLE_DEG))
outer_radius_total = outer_radius + TOOTH_DEPTH
gap_angle_deg = 360.0 / TOOTH_COUNT - TOOTH_WIDTH_ANGLE_DEG
gap_thickness = outer_radius_total * math.radians(gap_angle_deg)

gear = s3d.cone("Gear", ROOT_RADIUS * 2, GEAR_HEIGHT, d2=outer_radius_total * 2)
cutter = s3d.at(s3d.box("gap cutter", TOOTH_DEPTH, GEAR_HEIGHT, gap_thickness), x=outer_radius + TOOTH_DEPTH / 2, y=GEAR_HEIGHT / 2, rx=CONE_ANGLE_DEG)
s3d.cut(gear, s3d.at(cutter, on=s3d.ring(TOOTH_COUNT, 0)))
s3d.hole(gear, HOLE_DIAMETER)
s3d.chamfer(gear, CHAMFER_LEN, angle=1.0)