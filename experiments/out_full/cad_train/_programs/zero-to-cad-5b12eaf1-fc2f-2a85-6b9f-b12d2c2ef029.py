import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
CHAMFER = 1.0
HOLE_OFFSET = 20.0
HOLE_RADIUS = 4.0

base = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER), PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, PLATE_DEPTH), RIB_HEIGHT - CHAMFER / 2, on=base.face("top"))
cap = s3d.extrude("rib_cap", s3d.rect(RIB_WIDTH, PLATE_DEPTH), CHAMFER / 2, taper=45, on=rib.face("top"))
base = s3d.join(base, rib, cap)
s3d.hole(base, HOLE_RADIUS * 2, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])