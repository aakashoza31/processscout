import sand3d as s3d

CAP_LENGTH = 30.0
OUTER_DIA = 50.0
BORE_DIA = 20.0
POCKET_DIA = 30.0
POCKET_DEPTH = 8.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = OUTER_DIA / 2.0 - 10.0
MOUNT_HOLE_COUNT = 4
RIB_THICKNESS = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 6.0

cap = s3d.cylinder("Cap", OUTER_DIA, CAP_LENGTH)
s3d.chamfer(cap, CHAMFER_SIZE, edges="top bottom", angle=30.0)
s3d.hole(cap, BORE_DIA)
s3d.pocket(cap, s3d.circle(POCKET_DIA), depth=POCKET_DEPTH, on=cap.face("top"))
s3d.hole(cap, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET))
rib_floor = CAP_LENGTH - POCKET_DEPTH
ribs = s3d.at(s3d.box("Internal ribs", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(3, BORE_DIA / 2.0 - RIB_THICKNESS / 2.0), z=rib_floor)
s3d.join(cap, ribs)