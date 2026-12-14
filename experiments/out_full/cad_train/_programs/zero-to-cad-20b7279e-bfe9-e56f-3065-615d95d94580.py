import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 3.0
CAP_HEIGHT = 30.0
FLANGE_THICKNESS = 5.0
VENT_SPACING = 6.0
VENT_WIDTH = 4.0
THREAD_DIAMETER = 8.0
CHAMFER_SIZE = 0.8
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
vent_radius = inner_diameter / 2 + WALL_THICKNESS / 2
num_around = max(6, int((2 * math.pi * vent_radius) // VENT_SPACING))
num_rows = max(1, int((CAP_HEIGHT - FLANGE_THICKNESS) // VENT_SPACING))
cavity_depth = CAP_HEIGHT - FLANGE_THICKNESS
slot_depth = WALL_THICKNESS + 0.2
slot_height = VENT_SPACING * 0.8
cap = s3d.revolve("cap", [(0, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, CAP_HEIGHT - CHAMFER_SIZE), (OUTER_DIAMETER / 2 - CHAMFER_SIZE, CAP_HEIGHT), (0, CAP_HEIGHT)])
s3d.hole(cap, inner_diameter, depth=cavity_depth, on=s3d.Frame((0, 0, CAP_HEIGHT)))
s3d.hole(cap, THREAD_DIAMETER, depth=FLANGE_THICKNESS, on=(0, 0))
def vent_row(z):
    tool = s3d.box("vent", VENT_WIDTH, slot_height, slot_depth)
    return s3d.at(tool, on=s3d.ring(num_around, vent_radius), z=z)
vents = [vent_row(FLANGE_THICKNESS + VENT_SPACING / 2 + row * VENT_SPACING - slot_depth / 2) for row in range(num_rows)]
s3d.cut(cap, vents)