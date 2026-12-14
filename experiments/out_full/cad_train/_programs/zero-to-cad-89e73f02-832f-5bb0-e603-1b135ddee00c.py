import sand3d as s3d

OUTER_DIAMETER = 40.0
INNER_DIAMETER = 30.0
CAP_HEIGHT = 20.0
INTERIOR_BEVEL_HEIGHT = 5.0
BEVEL_DEPTH = 2.0
TOP_HOLE_DIAMETER = 5.0
TOP_HOLE_COUNT = 3
TOP_HOLE_CIRCLE_RADIUS = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
CHAMFER_DIST = 0.4

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
cap = s3d.revolve("Cap", [
    (outer_radius - CHAMFER_DIST, 0),
    (outer_radius, CHAMFER_DIST),
    (outer_radius, CAP_HEIGHT),
    (inner_radius + BEVEL_DEPTH, CAP_HEIGHT),
    (inner_radius, CAP_HEIGHT - INTERIOR_BEVEL_HEIGHT),
    (inner_radius, CHAMFER_DIST),
    (inner_radius + CHAMFER_DIST, 0),
])
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), x=inner_radius + RIB_THICKNESS / 2, y=CAP_HEIGHT / 2)
s3d.join(cap, rib)