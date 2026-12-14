import sand3d as s3d
import math

BASE_RADIUS = 6.0
BASE_DEPTH = 2.0
BASE_OFFSET = 25.0
BASE_CHAMFER_WIDTH = 1.5
BASE_CHAMFER_ANGLE = 60.0
TUBE_OUTER_RADIUS = 2.5
TUBE_INNER_RADIUS = 1.4
TUBE_HEIGHT = 7.0

base_bottom_radius = BASE_RADIUS - BASE_CHAMFER_WIDTH * math.cos(math.radians(BASE_CHAMFER_ANGLE))
base_chamfer_height = BASE_CHAMFER_WIDTH * math.sin(math.radians(BASE_CHAMFER_ANGLE))
profile = [
    (0, 0),
    (base_bottom_radius, 0),
    (BASE_RADIUS, base_chamfer_height),
    (BASE_RADIUS, BASE_DEPTH),
    (TUBE_OUTER_RADIUS, BASE_DEPTH),
    (TUBE_OUTER_RADIUS, BASE_DEPTH + TUBE_HEIGHT),
    (TUBE_INNER_RADIUS, BASE_DEPTH + TUBE_HEIGHT),
    (TUBE_INNER_RADIUS, BASE_DEPTH),
    (0, BASE_DEPTH),
]
s3d.revolve("single closed solid", profile)