import sand3d as s3d
import math

CAP_OUTER_DIA = 80.0
CAP_THICKNESS = 10.0
FLANGE_WIDTH = 15.0
HOLE_DIA = 8.0
COUNTERSINK_DIA = 14.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 3.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_COUNT = 4
RELIEF_DEPTH = 2.0
RELIEF_RADIUS = 12.0

cap_radius = CAP_OUTER_DIA / 2
flange_outer_radius = cap_radius + FLANGE_WIDTH
top_z = CAP_THICKNESS + FLANGE_WIDTH
relief_floor_z = top_z - RELIEF_DEPTH
hole_radius = HOLE_DIA / 2
countersink_radius = COUNTERSINK_DIA / 2
countersink_height = (countersink_radius - hole_radius) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
countersink_bottom_z = top_z - countersink_height
sink_radius_at_floor = hole_radius + (relief_floor_z - countersink_bottom_z) * (countersink_radius - hole_radius) / countersink_height
cap = s3d.revolve("Cap", [(hole_radius, 0), (cap_radius, 0), (cap_radius, CAP_THICKNESS), (flange_outer_radius, CAP_THICKNESS), (flange_outer_radius, top_z - CHAMFER_SIZE), (flange_outer_radius - CHAMFER_SIZE, top_z), (RELIEF_RADIUS, top_z), (RELIEF_RADIUS, relief_floor_z), (sink_radius_at_floor, relief_floor_z), (hole_radius, countersink_bottom_z)])
rib = s3d.box("Rib", RIB_WIDTH, CAP_THICKNESS, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, cap_radius - RIB_THICKNESS / 2))
s3d.join(cap, ribs)