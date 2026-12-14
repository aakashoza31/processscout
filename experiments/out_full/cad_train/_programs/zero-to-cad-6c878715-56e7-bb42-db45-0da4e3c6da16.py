import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
CHAMFER_PRIMARY = 2.0
CHAMFER_SECONDARY = 0.8
THREAD_MINOR_DIA = 8.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
TOP_NOTCH_WIDTH = 20.0
TOP_NOTCH_DEPTH = 5.0
SIDE_SLOT_WIDTH = 8.0
SIDE_SLOT_LENGTH = 30.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 6.0
RIB_SPACING = 15.0
POCKET_DEPTH = 10.0

body = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(body, CHAMFER_PRIMARY, edges="side")
s3d.chamfer(body, CHAMFER_SECONDARY, edges="all")
s3d.pocket(body, s3d.rect(TOP_NOTCH_WIDTH, TOP_NOTCH_DEPTH), depth=TOP_NOTCH_DEPTH, on=body.face("top").move(y=BLOCK_WIDTH / 2 - TOP_NOTCH_DEPTH / 2))
slot = s3d.at(s3d.box("Side slot", BLOCK_HEIGHT * 2, SIDE_SLOT_WIDTH, SIDE_SLOT_LENGTH), x=-BLOCK_LENGTH / 2, z=-5)
s3d.cut(body, slot)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=-2.5), z=BLOCK_HEIGHT)
s3d.join(body, ribs)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=BLOCK_WIDTH / 4))
s3d.pocket(body, s3d.rect(TOP_NOTCH_WIDTH, TOP_NOTCH_WIDTH), depth=POCKET_DEPTH, on=body.face("bottom"))
s3d.hole(body, THREAD_MINOR_DIA)
