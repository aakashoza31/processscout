import sand3d as s3d
import math

OUTER_RADIUS = 4.95
INTERMEDIATE_RADIUS = 3.85
HOLE_RADIUS = 2.0
THICKNESS = 2.5
CUT_DEPTH = 3.19
CHAMFER_WIDTH = 2.5
CHAMFER_ANGLE = math.radians(45.0)

half_thickness = THICKNESS / 2.0
inner_bevel_axial = min(CHAMFER_WIDTH * math.sin(CHAMFER_ANGLE), half_thickness * 0.8, (OUTER_RADIUS - HOLE_RADIUS) * 0.35)
inner_bevel_radial = inner_bevel_axial / math.tan(CHAMFER_ANGLE)
outer_bevel = min(THICKNESS / 8.0, (OUTER_RADIUS - INTERMEDIATE_RADIUS) / 2.0)
profile = [
    (HOLE_RADIUS + inner_bevel_radial, 0),
    (OUTER_RADIUS - outer_bevel, 0),
    (OUTER_RADIUS, outer_bevel),
    (OUTER_RADIUS, THICKNESS - outer_bevel),
    (OUTER_RADIUS - outer_bevel, THICKNESS),
    (HOLE_RADIUS + inner_bevel_radial, THICKNESS),
    (HOLE_RADIUS, THICKNESS - inner_bevel_axial),
    (HOLE_RADIUS, inner_bevel_axial),
]
washer = s3d.revolve("ParametricWasher", profile)