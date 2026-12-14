import sand3d as s3d

COVER_WIDTH = 80.0
COVER_LENGTH = 60.0
COVER_THICKNESS = 2.5
BEAD_HEIGHT = 0.8
BEAD_WIDTH = 2.0
VENT_ROWS = 5
VENT_COLS = 8
VENT_SPACING_X = 6.0
VENT_SPACING_Y = 6.0
VENT_WIDTH = 2.0
VENT_HEIGHT = 1.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 4.0
BOSS_HOLE_DIA = 4.0
MOUNT_HOLE_DIA = 3.0
CHAMFER_DISTANCE = 0.3

plate = s3d.extrude("cover", s3d.rect(COVER_WIDTH - 2 * BEAD_WIDTH, COVER_LENGTH - 2 * BEAD_WIDTH), COVER_THICKNESS)
frame = s3d.extrude("perimeter bead", s3d.rect(COVER_WIDTH, COVER_LENGTH, chamfer=CHAMFER_DISTANCE), COVER_THICKNESS + BEAD_HEIGHT)
opening = s3d.extrude("frame opening", s3d.rect(COVER_WIDTH - 2 * BEAD_WIDTH, COVER_LENGTH - 2 * BEAD_WIDTH, chamfer=CHAMFER_DISTANCE), COVER_THICKNESS + BEAD_HEIGHT)
frame = s3d.cut(frame, opening)
cover = s3d.join(plate, frame)
vent = s3d.extrude("vent cutter", s3d.rect(VENT_WIDTH, VENT_HEIGHT), COVER_THICKNESS + BEAD_HEIGHT + BOSS_HEIGHT)
s3d.cut(cover, s3d.at(vent, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y)))
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
cover = s3d.join(cover, boss)
s3d.hole(cover, BOSS_HOLE_DIA)