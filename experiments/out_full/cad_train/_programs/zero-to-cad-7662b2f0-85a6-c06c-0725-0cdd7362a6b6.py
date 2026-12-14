import sand3d as s3d
import math

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 60.0
HOUSING_HEIGHT = 20.0
WALL_THICKNESS = 5.0
SHAFT_DIAMETER = 8.0
SHAFT_COUNT = 6
SHAFT_CIRCLE_RADIUS = 20.0
CHAMFER_SIZE = 1.0

half_length = HOUSING_LENGTH / 2
half_width = HOUSING_WIDTH / 2
arc_center_x = half_length - WALL_THICKNESS
arc_center_y = 15.0
arc_radius = math.sqrt(WALL_THICKNESS ** 2 + arc_center_y ** 2)
arc_start = math.degrees(math.atan2(-arc_center_y, WALL_THICKNESS))
arc_end = arc_start + 180
shift_x = (half_length + arc_center_x + arc_radius) / 2
shift_y = arc_radius
# Outline corner coordinates are the housing's rectangular sides, translated to centre its bounding box.
outline = [(-half_length - shift_x, -half_width - shift_y), (half_length - shift_x, -half_width - shift_y), (half_length - shift_x, -shift_y), s3d.arc(center=(arc_center_x - shift_x, arc_center_y - shift_y), r=arc_radius, start=arc_start, end=arc_end), (-half_length - shift_x, half_width - shift_y)]
profile = s3d.poly(outline)
inner_profile = s3d.offset(profile, -WALL_THICKNESS)
housing = s3d.extrude("Housing", profile, HOUSING_HEIGHT)
cavity = s3d.extrude("HousingCavity", inner_profile, HOUSING_HEIGHT)
s3d.cut(housing, cavity)
s3d.chamfer(housing, CHAMFER_SIZE)