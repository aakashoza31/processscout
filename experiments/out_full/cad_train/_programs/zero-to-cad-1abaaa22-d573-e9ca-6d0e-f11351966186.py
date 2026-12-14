import sand3d as s3d

CAP_OUTER_DIAMETER = 80
CAP_HEIGHT = 30
WALL_THICKNESS = 3
LIP_EXTENSION = 5
LIP_HEIGHT = 5
VENT_HOLE_DIAMETER = 5
VENT_HOLE_COUNT = 12
BOSS_DIAMETER = 40
BOSS_DEPTH = 5
CHAMFER_DISTANCE = 1
RIB_THICKNESS = 1.5
RIB_HEIGHT = 20
RIB_COUNT = 4

outer_radius = CAP_OUTER_DIAMETER / 2
lip_outer_radius = outer_radius + LIP_EXTENSION
inner_radius = outer_radius - WALL_THICKNESS
solid = s3d.cylinder("Cap", lip_outer_radius * 2, CAP_HEIGHT)
s3d.hole(solid, VENT_HOLE_DIAMETER, depth=CAP_HEIGHT, on=s3d.ring(VENT_HOLE_COUNT, outer_radius - WALL_THICKNESS / 2))
s3d.pocket(solid, s3d.circle(BOSS_DIAMETER), depth=BOSS_DEPTH, on=solid.face("top"))
rib_tool = s3d.box("rib cut", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS)
rib_tool = s3d.at(rib_tool, z=(CAP_HEIGHT - RIB_HEIGHT) / 2 - RIB_THICKNESS / 2)
ribs = s3d.at(rib_tool, on=s3d.ring(RIB_COUNT, inner_radius - RIB_THICKNESS / 2))
s3d.cut(solid, ribs)
s3d.chamfer(solid, CHAMFER_DISTANCE, angle=30)