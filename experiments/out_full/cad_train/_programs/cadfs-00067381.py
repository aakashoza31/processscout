import sand3d as s3d

BASE_WIDTH = 2260.6
BASE_THICKNESS = 114.3
BASE_HEIGHT = 1968.5
POCKET_DEPTH = 25.4
MAIN_POCKET_WIDTH = 711.2
MAIN_POCKET_HEIGHT = 1828.8
SIDE_POCKET_WIDTH = 196.85
SIDE_POCKET_HEIGHT = 222.25

part = s3d.box("Part", BASE_WIDTH, BASE_THICKNESS, BASE_HEIGHT)
main_cutter = s3d.at(s3d.extrude("MainPocketCutter", s3d.rect(MAIN_POCKET_WIDTH, MAIN_POCKET_HEIGHT), POCKET_DEPTH), x=-221.6, y=-BASE_THICKNESS / 2, z=MAIN_POCKET_HEIGHT / 2, rx=-90)
left_cutter = s3d.at(s3d.extrude("LeftPocketCutter", s3d.rect(SIDE_POCKET_WIDTH, SIDE_POCKET_HEIGHT), POCKET_DEPTH), x=-1031.725, y=-BASE_THICKNESS / 2, z=SIDE_POCKET_HEIGHT / 2, rx=-90)
right_cutter = s3d.at(s3d.extrude("RightPocketCutter", s3d.rect(SIDE_POCKET_WIDTH, SIDE_POCKET_HEIGHT), POCKET_DEPTH), x=1031.725, y=-BASE_THICKNESS / 2, z=SIDE_POCKET_HEIGHT / 2, rx=-90)
s3d.cut(part, main_cutter, left_cutter, right_cutter)