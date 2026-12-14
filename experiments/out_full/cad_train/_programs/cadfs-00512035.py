import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 30.0
INNER_LENGTH = 71.95
INNER_WIDTH = 24.75
BOSS_X = 37.5
TOP_BOSS_Y = 15.0
BOTTOM_BOSS_Y = -16.5
BOSS_RADIUS = 3.0
HOLE_RADIUS = 1.5
BASE_Z = 25.0
FRAME_THICKNESS = 2.0
BOSS_HEIGHT = 7.0

frame = s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(INNER_LENGTH, INNER_WIDTH), FRAME_THICKNESS + 2.0, both=True)
s3d.cut(frame, opening)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
bosses = s3d.at(boss, on=[s3d.Frame((-BOSS_X, TOP_BOSS_Y, 0)), s3d.Frame((BOSS_X, TOP_BOSS_Y, 0)), s3d.Frame((-BOSS_X, BOTTOM_BOSS_Y, 0)), s3d.Frame((BOSS_X, BOTTOM_BOSS_Y, 0))])
s3d.join(frame, bosses)
s3d.hole(frame, 2 * HOLE_RADIUS, depth=BOSS_HEIGHT + 2.0, on=[s3d.Frame((-BOSS_X, TOP_BOSS_Y, 0)), s3d.Frame((BOSS_X, TOP_BOSS_Y, 0)), s3d.Frame((-BOSS_X, BOTTOM_BOSS_Y, 0)), s3d.Frame((BOSS_X, BOTTOM_BOSS_Y, 0))])