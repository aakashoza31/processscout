import sand3d as s3d
import math
MAX_DIAMETER = 80
MIN_DIAMETER = 30
LENGTH = 100
HUB_DIAMETER = 20
HUB_LENGTH = 15
MAIN_TAPER_LEN = 40
WALL_THICKNESS = 5
FLANGE_THICKNESS = 4
FLANGE_OUTER_DIA = MAX_DIAMETER + 10
FLANGE_HOLE_DIA = 5
NUM_FLANGE_HOLES = 6
CHAMFER_SIZE = 2
RING_COUNT = 2
RING_WIDTH = 2

hub_radius = HUB_DIAMETER / 2
max_radius = MAX_DIAMETER / 2
min_radius = MIN_DIAMETER / 2
hole_center_radius = FLANGE_OUTER_DIA / 2 - 10
taper_dx = min_radius - max_radius
taper_dz = LENGTH - (HUB_LENGTH + MAIN_TAPER_LEN)
taper_length = math.sqrt(taper_dx ** 2 + taper_dz ** 2)
chamfer_side_radius = min_radius - CHAMFER_SIZE * taper_dx / taper_length
chamfer_side_z = LENGTH - CHAMFER_SIZE * taper_dz / taper_length
body = s3d.revolve("OuterBody", [(0, 2), (hub_radius, 2), (hub_radius, HUB_LENGTH + 2), (max_radius, HUB_LENGTH + MAIN_TAPER_LEN + 2), (chamfer_side_radius, chamfer_side_z + 2), (min_radius - CHAMFER_SIZE, LENGTH + 2), (0, LENGTH + 2)])
flange = s3d.cylinder("Flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
s3d.join(body, flange)
s3d.hole(body, FLANGE_HOLE_DIA, on=s3d.ring(NUM_FLANGE_HOLES, hole_center_radius).move(z=FLANGE_THICKNESS), depth=FLANGE_THICKNESS)
