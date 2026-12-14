import sand3d as s3d

LENGTH = 650
WIDTH = 520
THICKNESS = 25
STRIP_WIDTH = 15
LEFT_STRIP_X = 100
RIGHT_STRIP_X = 535
PANEL_LEFT = 170
PANEL_RIGHT = 480
CORNER_OFFSET = 55
CORNER_RADIUS = 15
CORNER_LEFT_X = 165
CORNER_RIGHT_X = 485
CUT_DEPTH = 5

base = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
top = base.face("top")
s3d.pocket(base, s3d.rect(STRIP_WIDTH, WIDTH + 2), depth=CUT_DEPTH, on=top.move(x=LEFT_STRIP_X - LENGTH / 2 + STRIP_WIDTH / 2))
s3d.pocket(base, s3d.rect(PANEL_RIGHT - PANEL_LEFT, WIDTH + 2), depth=CUT_DEPTH, on=top.move(x=(PANEL_LEFT + PANEL_RIGHT - LENGTH) / 2))
s3d.pocket(base, s3d.rect(STRIP_WIDTH, WIDTH + 2), depth=CUT_DEPTH, on=top.move(x=RIGHT_STRIP_X - LENGTH / 2 + STRIP_WIDTH / 2))
s3d.pocket(base, s3d.circle(CORNER_RADIUS * 2), depth=CUT_DEPTH, on=s3d.grid(2, 2, CORNER_RIGHT_X - CORNER_LEFT_X, WIDTH - 2 * CORNER_OFFSET, on=top).move(x=(CORNER_LEFT_X + CORNER_RIGHT_X - LENGTH) / 2, y=(WIDTH / 2 - CORNER_OFFSET) - WIDTH / 2))