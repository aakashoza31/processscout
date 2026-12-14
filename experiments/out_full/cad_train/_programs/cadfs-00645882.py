import sand3d as s3d
import math

INNER_RADIUS = 79.5
MIDDLE_RADIUS = 82.0
OUTER_RADIUS = 87.5
MAIN_DEPTH = 15.0
RIM_DEPTH = 4.0
OUTER_CHAMFER_WIDTH = 1.0
INNER_CHAMFER_WIDTH = 2.0
CHAMFER_ANGLE = 70.0

outer_chamfer_height = OUTER_CHAMFER_WIDTH / math.tan(math.radians(CHAMFER_ANGLE))
inner_chamfer_height = INNER_CHAMFER_WIDTH / math.tan(math.radians(CHAMFER_ANGLE))

s3d.revolve("ParametricChamferedDisk", [
    (0, 0),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, RIM_DEPTH - outer_chamfer_height),
    (OUTER_RADIUS - OUTER_CHAMFER_WIDTH, RIM_DEPTH),
    (MIDDLE_RADIUS, RIM_DEPTH),
    (MIDDLE_RADIUS, MAIN_DEPTH - inner_chamfer_height),
    (MIDDLE_RADIUS - INNER_CHAMFER_WIDTH, MAIN_DEPTH),
    (INNER_RADIUS, MAIN_DEPTH),
    (0, MAIN_DEPTH),
])