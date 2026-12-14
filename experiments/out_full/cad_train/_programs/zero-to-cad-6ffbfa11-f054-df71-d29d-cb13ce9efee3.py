import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 8.0
TAB_LENGTH = 20.0
TAB_WIDTH = 15.0
FILLET_LARGE_RADIUS = 4.0
CHAMFER_SMALL = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_RADIUS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
CLEARANCE_DEPTH = 4.0
POCKET_MARGIN = 5.0
POCKET_WIDTH = JAW_WIDTH - 2 * POCKET_MARGIN
POCKET_LENGTH = JAW_LENGTH - 2 * POCKET_MARGIN

jaw = s3d.box("jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, JAW_THICKNESS + 0.5), y=JAW_WIDTH / 2 - 0.5)
s3d.join(jaw, tab)
ribs = s3d.at(s3d.box("rib", 2 * RIB_RADIUS, 2 * RIB_RADIUS, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING).move(x=-RIB_SPACING / 3, y=-JAW_WIDTH / 2 + 0.5))
s3d.join(jaw, ribs)
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(rx=90), depth=JAW_WIDTH + TAB_WIDTH + 10)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, CLEARANCE_DEPTH), x=JAW_LENGTH / 2 - SLOT_LENGTH / 2, z=JAW_THICKNESS + 0.5 - CLEARANCE_DEPTH)
s3d.cut(jaw, slot)
pocket_depth = JAW_THICKNESS / 2
pocket = s3d.at(s3d.box("pocket", POCKET_LENGTH, POCKET_WIDTH, pocket_depth), z=JAW_THICKNESS + 0.5 - pocket_depth)
s3d.cut(jaw, pocket)
s3d.chamfer(jaw, CHAMFER_SMALL, edges="all")