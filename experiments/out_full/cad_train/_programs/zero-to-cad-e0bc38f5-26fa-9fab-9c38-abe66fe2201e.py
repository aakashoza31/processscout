import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
GROOVE_LENGTH = 60.0
GROOVE_WIDTH = 30.0
GROOVE_DEPTH = 3.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_LENGTH = PLATE_LENGTH - 10.0
RIB_SPACING = 12.0
CHAMFER_DIST = 0.8
BOSS_RADIUS = 3.0
BOSS_HEIGHT = 4.0
POCKET_LENGTH = PLATE_LENGTH - 20.0
POCKET_WIDTH = PLATE_WIDTH - 30.0
POCKET_DEPTH = 2.0

hole_frames = s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y)
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, angle=30)
s3d.pocket(plate, s3d.rect(GROOVE_LENGTH, GROOVE_WIDTH), depth=GROOVE_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
ribs = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=-RIB_SPACING / 2)
rib_other = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=RIB_SPACING / 2)
s3d.join(plate, ribs, rib_other)
bosses = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), on=hole_frames)
s3d.join(plate, bosses)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("bottom"))