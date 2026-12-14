import sand3d as s3d

BASE_WIDTH = 40.0
BASE_HEIGHT = 20.0
CORNER_NOTCH_WIDTH = 8.0
CENTER_HOLE_DIAMETER = 6.0
BOSS_WIDTH = 12.0
BOSS_HEIGHT = 10.0
COUNTERBORE_DIAMETER = 14.0
THROUGH_HOLE_DIAMETER = 4.0
COUNTERBORE_DEPTH = 5.0
EDGE_CHAMFER = 1.0

half = BASE_WIDTH / 2
notch_edge = -half + CORNER_NOTCH_WIDTH
c = EDGE_CHAMFER
outline = [(-half + c, -half), (half - c, -half), (half, -half + c), (half, half - c), (half - c, half), (-half + c, half), (-half, half - c), (-half, notch_edge + c), (notch_edge + c, notch_edge), (notch_edge, notch_edge + c), (notch_edge, -half + c), (notch_edge - c, -half)]
part = s3d.extrude("Part", s3d.poly(outline), BASE_HEIGHT)
s3d.hole(part, CENTER_HOLE_DIAMETER)
boss = s3d.at(s3d.box("Boss", BOSS_WIDTH, BOSS_WIDTH, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(part, boss)
s3d.hole(part, THROUGH_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))