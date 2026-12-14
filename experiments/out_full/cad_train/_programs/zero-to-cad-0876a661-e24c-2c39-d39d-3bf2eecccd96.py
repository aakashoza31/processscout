import sand3d as s3d

OUTER_DIAMETER = 80
HEIGHT = 20
RIB_THICKNESS = 3
RIB_HEIGHT = 5
BLIND_HOLE_DIA = 30
BLIND_HOLE_DEPTH = HEIGHT - 2
SCREW_HOLE_DIA = 5
SCREW_HOLE_CIRCLE_RADIUS = 30
CHAMFER_SIZE = 1

base = s3d.cylinder("base", OUTER_DIAMETER, HEIGHT)
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=base.face("bottom"))
rib_inner = BLIND_HOLE_DIA / 2 + RIB_THICKNESS
rib_outer = rib_inner + RIB_THICKNESS
rib = s3d.tube("rib", rib_outer * 2, rib_inner * 2, RIB_HEIGHT)
rib = s3d.at(rib, z=HEIGHT)
s3d.join(base, rib)
s3d.hole(base, SCREW_HOLE_DIA, depth=HEIGHT + RIB_HEIGHT + CHAMFER_SIZE, on=s3d.ring(6, SCREW_HOLE_CIRCLE_RADIUS))
s3d.chamfer(base, CHAMFER_SIZE)