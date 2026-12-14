import sand3d as s3d
import math

CAP_OUTER_DIA = 80.0
CAP_HEIGHT = 30.0
WALL_THK = 4.0
FLANGE_OUTER_DIA = 90.0
FLANGE_HEIGHT = 6.0
CLEARANCE_HOLE_DIA = 20.0
CHAMFER_DIST = 2.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_COUNT = 4
VENT_SLOT_RADIUS = CAP_OUTER_DIA / 2.0 - WALL_THK / 2.0

cap_outer_rad = CAP_OUTER_DIA / 2.0
cap_inner_rad = cap_outer_rad - WALL_THK
flange_outer_rad = FLANGE_OUTER_DIA / 2.0
flange_inner_rad = flange_outer_rad - WALL_THK
slot_cut_depth = WALL_THK + 0.1
top_z = CAP_HEIGHT + FLANGE_HEIGHT

cap = s3d.revolve("Cap", [(cap_inner_rad, 0), (cap_outer_rad, 0), (cap_outer_rad, CAP_HEIGHT), (flange_outer_rad, CAP_HEIGHT), (flange_outer_rad, top_z), (flange_inner_rad, top_z), (flange_inner_rad, CAP_HEIGHT), (cap_inner_rad, CAP_HEIGHT)])
slot = s3d.at(s3d.box("VentSlot", VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, slot_cut_depth), x=VENT_SLOT_RADIUS, z=top_z - slot_cut_depth)
s3d.cut(cap, s3d.at(slot, on=s3d.ring(VENT_SLOT_COUNT, 0)))
s3d.chamfer(cap, CHAMFER_DIST, angle=math.degrees(0.5))