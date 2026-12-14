import sand3d as s3d

CAP_LENGTH = 80.0
CAP_WIDTH = 50.0
CAP_THICKNESS = 12.0
LATCH_WIDTH = 30.0
LATCH_HEIGHT = 10.0
LATCH_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 25.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 1.0

cap = s3d.at(s3d.extrude("Cap", s3d.ellipse(CAP_LENGTH, CAP_WIDTH), CAP_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)
s3d.pocket(cap, s3d.rect(LATCH_WIDTH, LATCH_HEIGHT), depth=LATCH_DEPTH + CHAMFER_SIZE / 2, on=cap.face("top"))
s3d.hole(cap, HOLE_DIAMETER, depth=HOLE_DEPTH + CHAMFER_SIZE / 2, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING, on=cap.face("top")))
rib = s3d.box("Rib", RIB_WIDTH, CAP_LENGTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(3, 1, RIB_SPACING))
s3d.join(cap, ribs)