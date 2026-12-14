import sand3d as s3d
import math

CONE_HEIGHT = 80.0
BASE_RADIUS = 45.0
TOP_RADIUS = 10.0
WALL_THICKNESS = 1.0
OUTLET_RADIUS = 3.0
OUTLET_LENGTH = 12.0
OUTLET_COUNT = 8
OUTLET_HEIGHT = 40.0
CHAMFER_DISTANCE = 0.5

slope = (BASE_RADIUS - TOP_RADIUS) / CONE_HEIGHT
radial_offset = WALL_THICKNESS * math.sqrt(1.0 + slope * slope)
inner_base_radius = BASE_RADIUS - slope * WALL_THICKNESS - radial_offset
inner_top_radius = BASE_RADIUS - slope * (CONE_HEIGHT - WALL_THICKNESS) - radial_offset
body = s3d.revolve("HollowCone", [(BASE_RADIUS, 0), (TOP_RADIUS, CONE_HEIGHT), (inner_top_radius, CONE_HEIGHT - WALL_THICKNESS), (inner_base_radius, WALL_THICKNESS)])
s3d.transform(body, rx=-90)