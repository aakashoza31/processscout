import sand3d as s3d
import math
OUTER_DIAMETER = 60
WALL_THICKNESS = 2
CAP_HEIGHT = 20
FLANGE_HEIGHT = 2
FLANGE_EXTRA_RADIUS = 3
DRAFT_ANGLE_DEG = 5
VENT_DIAMETER = 10
VENT_ANGLE_DEG = 30
RIM_CHAMFER = 0.5
RIB_WIDTH = 6
RIB_HEIGHT = 8
RIB_THICKNESS = 1
outer_radius = OUTER_DIAMETER / 2
flange_radius = outer_radius + FLANGE_EXTRA_RADIUS
inner_radius = outer_radius - WALL_THICKNESS
draft_reduction = CAP_HEIGHT * math.tan(math.radians(DRAFT_ANGLE_DEG))
top_outer_radius = outer_radius - draft_reduction
top_inner_radius = inner_radius - draft_reduction
cap = s3d.revolve("Cap", [(outer_radius, 0), (flange_radius, 0), (flange_radius, FLANGE_HEIGHT), (outer_radius, FLANGE_HEIGHT), (outer_radius, CAP_HEIGHT - FLANGE_HEIGHT), (top_outer_radius, CAP_HEIGHT - FLANGE_HEIGHT), (top_inner_radius, CAP_HEIGHT), (inner_radius, CAP_HEIGHT), (inner_radius, 0)])
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=outer_radius-RIB_THICKNESS/2, y=0, z=CAP_HEIGHT/2)
s3d.join(cap, rib)
s3d.chamfer(cap, RIM_CHAMFER, edges="top", angle=30)