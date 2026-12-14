import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
LENGTH = 100.0
FLANGE_THICKNESS = 6.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 8.0
CAVITY_WIDTH = OUTER_WIDTH - 2 * FLANGE_THICKNESS
CAVITY_HEIGHT = OUTER_HEIGHT - FLANGE_THICKNESS
WEB_THICKNESS = 4.0
WEB_GAP = 6.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 8.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3

base = s3d.extrude("channel", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), LENGTH)
interior = s3d.at(s3d.extrude("interior cutter", s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), LENGTH + 2), y=FLANGE_THICKNESS / 2, z=-1)
s3d.cut(base, interior)
web = s3d.extrude("web", s3d.rect(WEB_THICKNESS, CAVITY_HEIGHT), LENGTH)
s3d.join(base,
         s3d.at(s3d.copy(web), x=-OUTER_WIDTH / 2 + FLANGE_THICKNESS + WEB_THICKNESS / 2),
         s3d.at(web, x=OUTER_WIDTH / 2 - FLANGE_THICKNESS - WEB_THICKNESS / 2))
notch = s3d.at(s3d.box("notch cutter", NOTCH_DEPTH, NOTCH_WIDTH, LENGTH), x=OUTER_WIDTH / 2 - NOTCH_DEPTH, y=FLANGE_THICKNESS + NOTCH_WIDTH / 2 - OUTER_HEIGHT / 2, z=-LENGTH / 2)
s3d.cut(base, notch)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")