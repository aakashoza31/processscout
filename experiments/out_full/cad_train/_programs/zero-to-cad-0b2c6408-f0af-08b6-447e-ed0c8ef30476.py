import sand3d as s3d
CAP_OUTER_DIA = 80.0
CAP_THICKNESS = 15.0
CAP_INNER_DIA = 40.0
POCKET_RADIUS = 30.0
POCKET_DEPTH = 8.0
THREAD_CAVITY_DIA = 16.0
THREAD_CAVITY_DEPTH = 10.0
FILLET_SIZE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 60.0
MOUNT_HOLE_OFFSET = 10.0
HEX_SOCKET_FLAT = 10.0
HEX_SOCKET_DEPTH = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.0
RIB_SPACING = 20.0
cap = s3d.cylinder("cap", CAP_OUTER_DIA, CAP_THICKNESS)
s3d.hole(cap, CAP_INNER_DIA, depth=CAP_THICKNESS)
s3d.fillet(cap, FILLET_SIZE, edges=["top", "bottom", "hole.rim"])
s3d.pocket(cap, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=cap.face("bottom"))
s3d.hole(cap, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=MOUNT_HOLE_OFFSET))
ribs = s3d.extrude("rib_tool", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
ribs = s3d.at(ribs, on=s3d.grid(3, 1, RIB_SPACING).move(x=-CAP_OUTER_DIA / 2 + MOUNT_HOLE_OFFSET + RIB_SPACING / 2), z=CAP_THICKNESS - RIB_DEPTH)
s3d.cut(cap, ribs)