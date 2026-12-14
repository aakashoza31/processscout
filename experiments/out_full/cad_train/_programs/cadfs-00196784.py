import sand3d as s3d
import math

BASE_RADIUS = 27.5
EXTRUSION_DEPTH = 25.0
DRAFT_ANGLE_DEGREES = 3.0
CHAMFER_WIDTH = 5.0
SEGMENT_COUNT = 96

chamfer_start_height = EXTRUSION_DEPTH - CHAMFER_WIDTH
chamfer_start_radius = BASE_RADIUS - chamfer_start_height * math.tan(math.radians(DRAFT_ANGLE_DEGREES))
top_radius = chamfer_start_radius - CHAMFER_WIDTH
body = s3d.revolve("body", [(0, 0), (BASE_RADIUS, 0), (chamfer_start_radius, chamfer_start_height), (top_radius, EXTRUSION_DEPTH), (0, EXTRUSION_DEPTH)])