import sand3d as s3d

OUTER_DIAMETER = 80.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
BASE_THICKNESS = 4.0
RIM_CHAMFER = 1.0
DOWEL_DIAMETER = 10.0
DOWEL_LENGTH = 12.0
RIB_COUNT = 8
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
wall_height = HEIGHT - BASE_THICKNESS
cap = s3d.extrude("cap", s3d.circle(OUTER_DIAMETER), HEIGHT)
s3d.pocket(cap, s3d.circle(inner_radius * 2), depth=wall_height, on=cap.face("top"))
dowel = s3d.at(s3d.cylinder("dowel", DOWEL_DIAMETER, DOWEL_LENGTH), z=BASE_THICKNESS / 2 - DOWEL_LENGTH)
s3d.join(cap, dowel)
rib = s3d.at(s3d.box("internal rib", RIB_THICKNESS, RIB_WIDTH, wall_height), z=BASE_THICKNESS)
s3d.join(cap, s3d.at(rib, on=s3d.ring(RIB_COUNT, inner_radius + RIB_THICKNESS / 2)))
s3d.chamfer(cap, RIM_CHAMFER, edges="top")