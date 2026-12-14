import sand3d as s3d
LENGTH = 80.0
WIDTH = 50.0
HEIGHT = 30.0
BASE_FILLET_RADIUS = 3.0
CONICAL_BOTTOM_DIA = 40.0
CONICAL_TOP_DIA = 20.0
CONICAL_DEPTH = 20.0
RECESS_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 40.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
RIB_SPACING = 15.0
CHAMFER_DISTANCE = 1.0
body = s3d.box("body", LENGTH, WIDTH, HEIGHT)
s3d.fillet(body, BASE_FILLET_RADIUS, edges="bottom")
cone = s3d.at(s3d.cone("recess", CONICAL_BOTTOM_DIA, CONICAL_DEPTH, d2=CONICAL_TOP_DIA), z=HEIGHT - CONICAL_DEPTH)
s3d.cut(body, cone)
s3d.fillet(body, RECESS_FILLET_RADIUS, edges="top")
yface = s3d.Frame((0, 0, HEIGHT - MOUNT_HOLE_OFFSET), normal=(0, 1, 0))
xface = s3d.Frame((0, 0, HEIGHT - MOUNT_HOLE_OFFSET), normal=(1, 0, 0))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, LENGTH - 2 * MOUNT_HOLE_OFFSET, on=yface))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, WIDTH - 2 * MOUNT_HOLE_OFFSET, on=xface))
slot_depth = HEIGHT + CHAMFER_DISTANCE
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, slot_depth, SLOT_WIDTH), y=WIDTH / 2 - slot_depth / 2, z=-SLOT_WIDTH / 2)
s3d.cut(body, slot)
rib_count = int((LENGTH - RIB_SPACING) // (RIB_WIDTH + RIB_SPACING))
ribs = [s3d.at(s3d.box("rib", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), x=-LENGTH / 2 + RIB_SPACING + RIB_WIDTH / 2 + i * (RIB_WIDTH + RIB_SPACING)) for i in range(rib_count)]
s3d.join(body, ribs)
