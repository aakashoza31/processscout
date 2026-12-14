import sand3d as s3d

OUTER_DIAMETER = 30.0
WALL_THICKNESS = 2.0
CAP_HEIGHT = 20.0
LIP_HEIGHT = 3.0
LIP_THICKNESS = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 4.0
FILLET_RADIUS = 0.1

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
lip_outer_radius = outer_radius + LIP_THICKNESS
rib_overlap = FILLET_RADIUS / 10

cap = s3d.revolve("Cap", [
    (outer_radius, 0),
    (outer_radius, CAP_HEIGHT - LIP_HEIGHT),
    (lip_outer_radius, CAP_HEIGHT - LIP_HEIGHT),
    (lip_outer_radius, CAP_HEIGHT),
    (outer_radius, CAP_HEIGHT),
    (inner_radius, CAP_HEIGHT),
    (inner_radius, 0),
])
rib = s3d.box("InternalRib", RIB_WIDTH + rib_overlap, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, x=inner_radius - RIB_WIDTH / 2, z=CAP_HEIGHT - LIP_HEIGHT - RIB_HEIGHT)
s3d.join(cap, rib)