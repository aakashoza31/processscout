import sand3d as s3d

BAR_HALF_LENGTH = 60.0
BAR_HALF_WIDTH = 5.0
THICKNESS = 3.0
BOSS_RADIUS = 7.0
CENTER_HOLE_RADIUS = 2.0
SMALL_HOLE_RADIUS = 1.5
SMALL_HOLE_X = -30.0
NOTCH_LEFT = -56.0
NOTCH_RIGHT = -52.0
NOTCH_BOTTOM = 3.0
NOTCH_TOP = BAR_HALF_WIDTH

part = s3d.extrude("part", s3d.rect(2.0 * BAR_HALF_LENGTH, 2.0 * BAR_HALF_WIDTH), THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2.0 * BOSS_RADIUS, THICKNESS), x=0.0, y=0.0)
s3d.join(part, boss)
notch = s3d.at(s3d.box("notch", NOTCH_RIGHT - NOTCH_LEFT, NOTCH_TOP - NOTCH_BOTTOM, THICKNESS + 2.0), x=(NOTCH_LEFT + NOTCH_RIGHT) / 2.0, y=(NOTCH_BOTTOM + NOTCH_TOP) / 2.0, z=-1.0)
s3d.cut(part, notch)
s3d.hole(part, 2.0 * CENTER_HOLE_RADIUS, on=(0.0, 0.0))
s3d.hole(part, 2.0 * SMALL_HOLE_RADIUS, on=(SMALL_HOLE_X, 0.0))