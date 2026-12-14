import sand3d as s3d

OUTER_DIAMETER = 80.0
SEAL_THICKNESS = 4.0
LIP_HEIGHT = 6.0
LIP_WIDTH = 2.0
BASE_HEIGHT = 5.0
RIM_CHAMFER = 0.8

inner_radius = OUTER_DIAMETER / 2 - SEAL_THICKNESS
outer_radius = OUTER_DIAMETER / 2
lip_outer_radius = outer_radius + LIP_WIDTH
total_height = BASE_HEIGHT + LIP_HEIGHT
seal = s3d.revolve("Seal", [
    (inner_radius, 0),
    (inner_radius, BASE_HEIGHT),
    (outer_radius, BASE_HEIGHT),
    (outer_radius, total_height - RIM_CHAMFER),
    (outer_radius + RIM_CHAMFER, total_height),
    (lip_outer_radius - RIM_CHAMFER, total_height),
    (lip_outer_radius, total_height - RIM_CHAMFER),
    (lip_outer_radius, 0),
])