import sand3d as s3d

OUTER_WIDTH = 79.155
OUTER_HEIGHT = 30.05
PANEL_WIDTH = 78.41
PANEL_HEIGHT = 13.51
BASE_DEPTH = 2.032
PANEL_DEPTH = 3.048
ENGRAVE_DEPTH = PANEL_DEPTH - BASE_DEPTH
TEXT_HEIGHT = 9.0

base = s3d.box("Base", OUTER_WIDTH, OUTER_HEIGHT, BASE_DEPTH)
panel = s3d.at(s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, ENGRAVE_DEPTH), z=BASE_DEPTH)
s3d.join(base, panel)
letters = s3d.extrude("MILES engraving", s3d.text("MILES", TEXT_HEIGHT), ENGRAVE_DEPTH + 0.5)
letters = s3d.at(letters, z=BASE_DEPTH)
s3d.cut(base, letters)