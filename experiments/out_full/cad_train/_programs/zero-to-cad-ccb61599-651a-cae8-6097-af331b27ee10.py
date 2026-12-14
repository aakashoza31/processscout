import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
CENTRAL_CYL_DIAMETER = 30.0
CENTRAL_CYL_DEPTH = 6.0
CLEARANCE_HOLE_DIAMETER = 8.0
CLEARANCE_HOLE_RADIUS = 25.0
RIB_LENGTH = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 30.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 2.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.pocket(base, s3d.circle(CENTRAL_CYL_DIAMETER), depth=CENTRAL_CYL_DEPTH, on=base.face("top"))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(4, CLEARANCE_HOLE_RADIUS).move(z=BASE_THICKNESS))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")

ribs = s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(1, 3, 0, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)