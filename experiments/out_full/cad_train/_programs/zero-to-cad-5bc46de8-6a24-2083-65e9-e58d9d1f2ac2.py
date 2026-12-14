import sand3d as s3d
import math

STRUT_LENGTH = 80.0
BASE_DIAMETER = 60.0
TOP_DIAMETER = 30.0
WALL_THICKNESS = 4.0
BASE_PLATE_DIAMETER = 80.0
BASE_PLATE_THICKNESS = 8.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLES_TOP_X = 4
HOLES_TOP_Y = 2

wall_slope = (BASE_DIAMETER / 2 - TOP_DIAMETER / 2) / STRUT_LENGTH
inner_bottom_z = WALL_THICKNESS
inner_top_z = STRUT_LENGTH - WALL_THICKNESS
inner_radial_offset = WALL_THICKNESS * math.sqrt(1 + wall_slope ** 2)
inner_bottom_radius = BASE_DIAMETER / 2 - wall_slope * inner_bottom_z - inner_radial_offset
inner_top_radius = BASE_DIAMETER / 2 - wall_slope * inner_top_z - inner_radial_offset
x_spacing = (TOP_DIAMETER - 2 * FILLET_RADIUS) / (HOLES_TOP_X + 1)
y_spacing = (TOP_DIAMETER - 2 * FILLET_RADIUS) / (HOLES_TOP_Y + 1)

body = s3d.cone("Tapered hollow strut", BASE_DIAMETER, STRUT_LENGTH, d2=TOP_DIAMETER)
plate = s3d.at(s3d.cylinder("Base plate", BASE_PLATE_DIAMETER, BASE_PLATE_THICKNESS), z=-BASE_PLATE_THICKNESS)
s3d.join(body, plate)
cavity = s3d.at(s3d.cone("Inner cavity", 2 * inner_bottom_radius, inner_top_z - inner_bottom_z, d2=2 * inner_top_radius), z=inner_bottom_z)
s3d.cut(body, cavity)
s3d.fillet(body, FILLET_RADIUS)
holes = s3d.grid(HOLES_TOP_X, HOLES_TOP_Y, x_spacing, y_spacing).move(z=STRUT_LENGTH - WALL_THICKNESS / 2)
s3d.hole(body, HOLE_DIAMETER, on=holes, depth=WALL_THICKNESS * 3)