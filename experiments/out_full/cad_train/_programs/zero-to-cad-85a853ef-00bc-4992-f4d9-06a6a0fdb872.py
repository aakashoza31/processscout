import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
GEAR_THICKNESS = 12.0
TOOTH_DEPTH = 5.0
NUMBER_OF_TEETH = 34
TOOTH_FILL_FACTOR = 0.5
CENTRAL_BOSS_DIAMETER = 20.0
CENTRAL_BOSS_HEIGHT = 6.0
EDGE_FILLET_RADIUS = 1.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
pitch_angle = 2 * math.pi / NUMBER_OF_TEETH
tooth_angle = pitch_angle * TOOTH_FILL_FACTOR
gap_angle = pitch_angle - tooth_angle
average_radius = inner_radius + TOOTH_DEPTH / 2
gap_width = 2 * average_radius * math.tan(gap_angle / 2)

gear = s3d.at(s3d.cylinder("Gear", OUTER_DIAMETER, GEAR_THICKNESS), z=GEAR_THICKNESS / 2)
s3d.hole(gear, INNER_DIAMETER)
tooth = s3d.box("Tooth", TOOTH_DEPTH, gap_width, GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(NUMBER_OF_TEETH, inner_radius + TOOTH_DEPTH / 2))
s3d.join(gear, teeth)
boss = s3d.cylinder("Central boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT)
s3d.fillet(boss, EDGE_FILLET_RADIUS, edges="top")
boss = s3d.at(boss, z=GEAR_THICKNESS + GEAR_THICKNESS / 2)
s3d.join(gear, boss)