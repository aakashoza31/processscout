import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_THICKNESS = 10.0
LABEL_WIDTH = 30.0
LABEL_HEIGHT = 15.0
LABEL_DEPTH = 2.0
FASTENER_DIAMETER = 5.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 20.0
GROOVE_DEPTH = 0.5
GROOVE_OFFSET = 2.0

cap = s3d.cylinder("Cap", CAP_DIAMETER, CAP_THICKNESS)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top bottom", angle=30)
s3d.hole(cap, FASTENER_DIAMETER)
s3d.pocket(cap, s3d.rect(LABEL_WIDTH, LABEL_HEIGHT), depth=LABEL_DEPTH, on=cap.face("top"))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(2, 1, 2 * RIB_OFFSET))
s3d.join(cap, ribs)
groove = s3d.cylinder("groove cutter", CAP_DIAMETER - 2 * GROOVE_OFFSET, GROOVE_DEPTH)
s3d.cut(cap, groove)