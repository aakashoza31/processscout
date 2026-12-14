import sand3d as s3d
import math

HANDLE_LENGTH = 80.0
OUTER_RADIUS = 15.0
WALL_THICKNESS = 3.0
CHAMFER_LENGTH = 5.0
CENTRAL_HOLE_DIAMETER = 5.0
KNURL_START_RATIO = 0.3
KNURL_END_RATIO = 0.7
KNURL_DEPTH = 1.0
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 5.0
KNURL_COUNT = 30
KNURL_OVERLAP = 0.2

inner_radius = OUTER_RADIUS - WALL_THICKNESS
knurl_start = HANDLE_LENGTH * KNURL_START_RATIO
knurl_end = HANDLE_LENGTH * KNURL_END_RATIO
knurl_center_z = (knurl_start + knurl_end) / 2
ridge_center_radius = OUTER_RADIUS - KNURL_OVERLAP + KNURL_DEPTH / 2
outer_chamfer_start = HANDLE_LENGTH - CHAMFER_LENGTH
inner_top_z = HANDLE_LENGTH - WALL_THICKNESS
inner_chamfer_offset = WALL_THICKNESS * math.sqrt(2)
inner_chamfer_start = HANDLE_LENGTH - CHAMFER_LENGTH - inner_chamfer_offset
inner_chamfer_radius = OUTER_RADIUS - CHAMFER_LENGTH - inner_chamfer_offset

body = s3d.revolve("handle", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, outer_chamfer_start), (OUTER_RADIUS-CHAMFER_LENGTH, HANDLE_LENGTH), (inner_chamfer_radius, inner_top_z), (inner_radius, inner_chamfer_start), (inner_radius, WALL_THICKNESS), (0, WALL_THICKNESS)])
s3d.hole(body, CENTRAL_HOLE_DIAMETER, on=body.face("bottom"), depth=WALL_THICKNESS)
ridge = s3d.box("knurl_ridge", KNURL_DEPTH, KNURL_WIDTH, KNURL_HEIGHT)
ridge = s3d.at(ridge, x=ridge_center_radius, z=knurl_center_z - KNURL_HEIGHT / 2)
ridges = s3d.at(ridge, on=s3d.ring(KNURL_COUNT, 0))
s3d.join(body, ridges)
