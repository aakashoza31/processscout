import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 5.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 12.0
OUTER_CHAMFER = 1.0
HOLE_DIAMETER = 5.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 8.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 5.0

boss_x = BRACKET_LENGTH / 2 - BOSS_RADIUS - 5
plate = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=OUTER_CHAMFER), BRACKET_THICKNESS)
notch = s3d.box("Notch cutter", NOTCH_WIDTH, NOTCH_DEPTH, BRACKET_THICKNESS + 2)
notches = [s3d.at(s3d.copy(notch), x=BRACKET_LENGTH / 2 - NOTCH_WIDTH / 2, y=BRACKET_WIDTH / 2 - NOTCH_DEPTH / 2, z=-1), s3d.at(s3d.copy(notch), x=-BRACKET_LENGTH / 2 + NOTCH_WIDTH / 2, y=BRACKET_WIDTH / 2 - NOTCH_DEPTH / 2, z=-1), s3d.at(s3d.copy(notch), x=BRACKET_LENGTH / 2 - NOTCH_WIDTH / 2, y=-BRACKET_WIDTH / 2 + NOTCH_DEPTH / 2, z=-1), s3d.at(notch, x=-BRACKET_LENGTH / 2 + NOTCH_WIDTH / 2, y=-BRACKET_WIDTH / 2 + NOTCH_DEPTH / 2, z=-1)]
s3d.cut(plate, notches)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(1, 2, 0, BRACKET_WIDTH / 2, on=s3d.Frame((-BRACKET_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0, 0))))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=boss_x)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, BRACKET_WIDTH - 2 * NOTCH_WIDTH, RIB_HEIGHT), x=boss_x)
s3d.join(plate, boss, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.Frame((boss_x, 0, 0)), depth=BOSS_HEIGHT + 2)
s3d.chamfer(plate, 0.5, edges="top")