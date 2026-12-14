import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 50.0
COVER_THICKNESS = 4.0
CHAMFER_DIST = 0.5
HOLE_DIA = 5.0
CSK_DIA = 10.0
CSK_ANGLE = 45.0
HOLE_OFFSET = 10.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 60.0
SLOT_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_LENGTH = COVER_LENGTH - 2 * HOLE_OFFSET
RIB_SPACING = 20.0

cover = s3d.box("cover", COVER_LENGTH, COVER_WIDTH, COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_DIST, angle=30)
s3d.pocket(cover, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=cover.face("top"))
slot_center_y = -COVER_WIDTH / 2 + SLOT_OFFSET + SLOT_WIDTH / 2
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), COVER_THICKNESS + COVER_THICKNESS), y=slot_center_y)
s3d.cut(cover, slot)
s3d.hole(cover, HOLE_DIA, on=s3d.grid(2, 2, COVER_LENGTH - 2 * HOLE_OFFSET, COVER_WIDTH - 2 * HOLE_OFFSET), csk=(CSK_DIA, CSK_ANGLE))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, RIB_SPACING))
ribs = s3d.at(ribs, z=COVER_THICKNESS)
s3d.join(cover, ribs)