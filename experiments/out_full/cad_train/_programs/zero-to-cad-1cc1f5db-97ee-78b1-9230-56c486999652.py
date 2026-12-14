import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
CAP_HEIGHT = 30
LIP_REDUCTION = 2
LIP_HEIGHT = 3
VENT_DIAMETER = 10
VENT_OFFSET = 15
FILLET_RADIUS = 1
CHAMFER_SIZE = 0.5
RIB_WIDTH = 5
RIB_HEIGHT = 10
RIB_DEPTH = 2

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
lip_inner_radius = inner_radius - LIP_REDUCTION
cavity_height = CAP_HEIGHT - 2 * WALL_THICKNESS
vent_cutter_length = WALL_THICKNESS + 2 * WALL_THICKNESS

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.cut(cap, s3d.at(s3d.cylinder("Cavity", inner_radius * 2, cavity_height), z=WALL_THICKNESS))
s3d.cut(cap, s3d.cylinder("Underside recess", lip_inner_radius * 2, LIP_HEIGHT))
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
s3d.join(cap, s3d.at(s3d.copy(rib), x=outer_radius))
s3d.join(cap, s3d.at(s3d.copy(rib), y=outer_radius))
s3d.join(cap, s3d.at(s3d.copy(rib), x=-outer_radius))
s3d.join(cap, s3d.at(rib, y=-outer_radius))
vent = s3d.at(s3d.cylinder("Vent cutter", VENT_DIAMETER, vent_cutter_length), x=outer_radius-WALL_THICKNESS/2, z=VENT_OFFSET, ry=90)
s3d.cut(cap, vent)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)