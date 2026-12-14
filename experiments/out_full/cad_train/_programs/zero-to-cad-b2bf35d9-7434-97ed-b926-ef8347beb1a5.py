import sand3d as s3d

LEAF_WIDTH = 60.0
LEAF_DEPTH = 40.0
LEAF_THICKNESS = 3.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
SOCKET_WIDTH = 20.0
SOCKET_DEPTH = 30.0
SOCKET_HEIGHT = 8.0
PIN_DIAMETER = 5.0
CHAMFER = 0.5

leaf = s3d.extrude("Hinge leaf", s3d.rect(LEAF_WIDTH, LEAF_DEPTH, chamfer=CHAMFER), LEAF_THICKNESS)
s3d.pocket(leaf, s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH, chamfer=CHAMFER), depth=SOCKET_HEIGHT, on=leaf.face("top").move(x=-10))
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER), RIB_HEIGHT), on=s3d.grid(1, 2, 0, 36).move(z=LEAF_THICKNESS))
s3d.join(leaf, ribs)