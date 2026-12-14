import sand3d as s3d

FLANGE_OUTER_DIA = 80.0
FLANGE_THICKNESS = 10.0
MOUNT_HOLE_DIA = 12.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 20.0
RIB_LENGTH = FLANGE_OUTER_DIA - 20.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = 6.0
BLIND_HOLE_RADIUS_FROM_CENTER = (FLANGE_OUTER_DIA / 2) - 15.0
FILLET_RADIUS = 1.0

flange = s3d.cylinder("flange", FLANGE_OUTER_DIA, FLANGE_THICKNESS)
s3d.hole(flange, MOUNT_HOLE_DIA)
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, z=-FLANGE_THICKNESS / 2)
rib_limit = s3d.cylinder("rib footprint limit", FLANGE_OUTER_DIA, RIB_HEIGHT + FLANGE_THICKNESS)
rib_limit = s3d.at(rib_limit, z=-FLANGE_THICKNESS / 2)
rib = s3d.intersect(rib, rib_limit)
flange = s3d.join(flange, rib)
s3d.hole(flange, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.ring(4, BLIND_HOLE_RADIUS_FROM_CENTER))
s3d.fillet(flange, FILLET_RADIUS, edges="bottom")