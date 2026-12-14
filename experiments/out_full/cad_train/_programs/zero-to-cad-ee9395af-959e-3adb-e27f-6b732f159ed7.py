import sand3d as s3d
LEAF_LEN = 70
LEAF_HEIGHT = 20
THICKNESS = 5
RIB_EXTENSION = 15
FILLET_RADIUS = 2
NOTCH_WIDTH = 8
NOTCH_DEPTH = 4
PIN_SLOT_DIA = 6
MOUNT_HOLE_DIA = 5
CHAMFER_DIST = 1

leaf = s3d.extrude("leaf", s3d.rect(LEAF_LEN, LEAF_HEIGHT), THICKNESS)
notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, THICKNESS + THICKNESS), x=5, y=LEAF_HEIGHT/2-NOTCH_DEPTH/2, z=-THICKNESS/2)
leaf = s3d.cut(leaf, notch)
s3d.delete(notch)
s3d.hole(leaf, PIN_SLOT_DIA, on=(LEAF_LEN/2, LEAF_HEIGHT/2))
mount_tool = s3d.at(s3d.cylinder("mount_tool", MOUNT_HOLE_DIA, LEAF_LEN + RIB_EXTENSION), ry=90, x=0, y=LEAF_HEIGHT/4, z=THICKNESS)
leaf = s3d.cut(leaf, mount_tool, s3d.at(s3d.copy(mount_tool), y=3*LEAF_HEIGHT/4))
s3d.delete(mount_tool)
s3d.chamfer(leaf, FILLET_RADIUS, edges="side", angle=30)