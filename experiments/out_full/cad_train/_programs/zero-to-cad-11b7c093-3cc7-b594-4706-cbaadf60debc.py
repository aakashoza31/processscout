import sand3d as s3d

BAR_LENGTH = 90.0
BAR_WIDTH = 25.0
BAR_HEIGHT = 15.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 5.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 6.0
CHAMFER = 0.8
INSERT_DIAMETER = 4.0
CSK_DIAMETER = 7.5
CSK_ANGLE = 90
INSERT_DEPTH = 8.0
INSERT_SPACING = 60.0

clearance = CHAMFER / 10
bar = s3d.box("WallMountSupportBar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
groove = s3d.extrude("GrooveCutter", s3d.poly([(-GROOVE_WIDTH / 2, 0), (GROOVE_WIDTH / 2, 0), (0, GROOVE_DEPTH + clearance)]), BAR_WIDTH + 2 * clearance, on=s3d.Frame((0, -BAR_WIDTH / 2 - clearance, BAR_HEIGHT - GROOVE_DEPTH)))
bar = s3d.cut(bar, groove)
bar = s3d.pocket(bar, s3d.rect(BAR_LENGTH + 2 * clearance, SLOT_WIDTH), depth=SLOT_HEIGHT + clearance, on=bar.face("bottom"))
bar = s3d.hole(bar, INSERT_DIAMETER, depth=INSERT_DEPTH, csk=(CSK_DIAMETER, CSK_ANGLE), on=s3d.grid(2, 1, INSERT_SPACING).move(z=BAR_HEIGHT))
bar = s3d.chamfer(bar, CHAMFER, edges="top bottom")