import sand3d as s3d
import math

GEAR_HEIGHT = 30.0
GEAR_CONE_BASE_DIA = 80.0
GEAR_CONE_TOP_DIA = 40.0
NUMBER_OF_TEETH = 24
TOOTH_COVERAGE_FACTOR = 0.4
HUB_DIAMETER = 20.0
THREAD_DIAMETER = HUB_DIAMETER - 4.0
CHAMFER_SIZE = 1.0

root_radius = GEAR_CONE_TOP_DIA / 2
outer_radius = GEAR_CONE_BASE_DIA / 2
half_tooth_angle = math.radians(360 / NUMBER_OF_TEETH * TOOTH_COVERAGE_FACTOR / 2)
inner_x = root_radius * math.cos(half_tooth_angle)
inner_y = root_radius * math.sin(half_tooth_angle)
outer_x = outer_radius * math.cos(half_tooth_angle)
outer_y = outer_radius * math.sin(half_tooth_angle)
gear = s3d.cone("gear", GEAR_CONE_BASE_DIA, GEAR_HEIGHT, d2=GEAR_CONE_TOP_DIA)
teeth = s3d.extrude("tooth", s3d.poly([(inner_x, -inner_y), (outer_x, -outer_y), (outer_x, outer_y), (inner_x, inner_y)]), GEAR_HEIGHT)
teeth = s3d.at(teeth, on=s3d.ring(NUMBER_OF_TEETH, 0))
s3d.join(gear, teeth)
s3d.hole(gear, THREAD_DIAMETER)
s3d.chamfer(gear, CHAMFER_SIZE, angle=35)
