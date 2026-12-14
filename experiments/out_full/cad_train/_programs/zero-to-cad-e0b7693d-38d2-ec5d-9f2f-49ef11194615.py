import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_HOLE_DIAMETER = 30.0
CAP_THICKNESS = 10.0
BLIND_HOLE_DEPTH = 8.0
RIB_RADIAL_WIDTH = 5.0
RIB_HEIGHT = 2.0
INNER_RIB_WIDTH = 3.0
INNER_RIB_HEIGHT = 1.5
CHAMFER_DISTANCE = 1.0

cap = s3d.extrude("Parametric cap", s3d.circle(OUTER_DIAMETER), CAP_THICKNESS)
s3d.hole(cap, INNER_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH)

rim_outer = s3d.extrude("peripheral rib outer", s3d.circle(OUTER_DIAMETER), RIB_HEIGHT)
rim_inner = s3d.extrude("peripheral rib cutter", s3d.circle(OUTER_DIAMETER - 2 * RIB_RADIAL_WIDTH), RIB_HEIGHT)
s3d.cut(rim_outer, rim_inner)
s3d.at(rim_outer, z=CAP_THICKNESS)
s3d.join(cap, rim_outer)

rib_span = INNER_HOLE_DIAMETER + 2 * INNER_RIB_WIDTH
rib_x = s3d.extrude("internal rib x", s3d.rect(rib_span, INNER_RIB_WIDTH), INNER_RIB_HEIGHT)
rib_y = s3d.extrude("internal rib y", s3d.rect(INNER_RIB_WIDTH, rib_span), INNER_RIB_HEIGHT)
s3d.at(rib_x, z=CAP_THICKNESS)
s3d.at(rib_y, z=CAP_THICKNESS)
s3d.join(cap, rib_x, rib_y)
s3d.chamfer(cap, CHAMFER_DISTANCE, angle=30)
