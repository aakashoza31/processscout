import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_LENGTH = 40.0
OUTER_HEIGHT = 15.0
BEARING_DIAMETER = 30.0
BEARING_DEPTH = 8.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 5.0
SLOT_WIDTH = 4.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.2
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 30.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0

base = s3d.extrude("Base", s3d.rect(OUTER_WIDTH, OUTER_LENGTH, chamfer=CHAMFER_DIST), OUTER_HEIGHT)
ribs = s3d.at(s3d.box("Underside rib", RIB_WIDTH, OUTER_LENGTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
s3d.hole(base, BEARING_DIAMETER, depth=BEARING_DEPTH, on=base.face("top"))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH, r=FILLET_RADIUS), depth=POCKET_DEPTH, on=base.face("top").move(y=5))
vertical_slot = s3d.at(s3d.box("Vertical slot", SLOT_WIDTH, OUTER_LENGTH + 2 * CHAMFER_DIST, OUTER_HEIGHT + 2 * CHAMFER_DIST), z=-CHAMFER_DIST)
horizontal_slot = s3d.at(s3d.box("Horizontal slot", OUTER_WIDTH + 2 * CHAMFER_DIST, SLOT_WIDTH, OUTER_HEIGHT + 2 * CHAMFER_DIST), z=-CHAMFER_DIST)
s3d.cut(base, vertical_slot, horizontal_slot)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-MOUNT_SPACING / 2, 0), (MOUNT_SPACING / 2, 0)])