import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 40.0
BASE_THICKNESS = 8.0
CLEARANCE_HOLE_DIAMETER = 12.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
TOP_CHAMFER = 1.0
OVERLAP = 0.5

base = s3d.box("base", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
rib = s3d.extrude("outer_rib", s3d.rect(BASE_WIDTH + 2 * RIB_THICKNESS, BASE_HEIGHT + 2 * RIB_THICKNESS), RIB_HEIGHT)
rib = s3d.at(rib, z=BASE_THICKNESS - OVERLAP)
s3d.join(base, rib)
s3d.pocket(base, s3d.rect(BASE_WIDTH, BASE_HEIGHT), depth=RIB_HEIGHT - OVERLAP, on=base.face("top"))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER)
s3d.chamfer(base, TOP_CHAMFER, edges="top")