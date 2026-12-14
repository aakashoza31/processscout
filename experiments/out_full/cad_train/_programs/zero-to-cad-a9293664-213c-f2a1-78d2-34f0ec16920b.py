import sand3d as s3d
import math

GEAR_OUTER_DIAMETER = 80.0
GEAR_BASE_DIAMETER = 70.0
GEAR_THICKNESS = 12.0
NUM_TEETH = 20
CAVITY_DIAMETER = 30.0
CAVITY_DEPTH = 6.0
BALANCE_HOLE_DIAMETER = 6.0
BALANCE_HOLE_RADIUS = 25.0

root_radius = GEAR_BASE_DIAMETER / 2
outer_radius = GEAR_OUTER_DIAMETER / 2
tooth_height = outer_radius - root_radius
overlap = 0.5
tooth_dx = tooth_height + overlap
tooth_width = (root_radius + outer_radius) / 2 * (2 * math.pi / NUM_TEETH) * 0.8
cutter_depth = 2 * GEAR_THICKNESS

g = s3d.cylinder("Gear", GEAR_BASE_DIAMETER, GEAR_THICKNESS)
tooth = s3d.box("Tooth", tooth_dx, tooth_width, GEAR_THICKNESS)
tooth_center_radius = root_radius - overlap / 2 + tooth_dx / 2
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, tooth_center_radius))
g = s3d.join(g, teeth)
s3d.hole(g, CAVITY_DIAMETER, depth=CAVITY_DEPTH, on=g.face("top"))
s3d.hole(g, BALANCE_HOLE_DIAMETER, on=s3d.grid(8, 1, BALANCE_HOLE_RADIUS).move(y=0))