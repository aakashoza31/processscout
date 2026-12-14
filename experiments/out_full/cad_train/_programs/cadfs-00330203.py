import sand3d as s3d

BAR_DEPTH = 5.0
BAR_HALF_WIDTH = 2.5
HORIZONTAL_HALF_LENGTH = 110.25
VERTICAL_BOTTOM = -105.19
VERTICAL_TOP = 113.81
END_TAB_LENGTH = 5.0
END_TAB_WIDTH = 15.0
END_TAB_X_RIGHT = 100.0
END_TAB_X_LEFT = -105.0
TOP_TAB_X = -10.0
TOP_TAB_WIDTH = 15.0
TOP_TAB_BOTTOM = 104.31
TOP_TAB_HEIGHT = 5.0
BOTTOM_TAB_X = -10.0
BOTTOM_TAB_BOTTOM = -100.69
BOTTOM_TAB_HEIGHT = 5.0

horizontal = s3d.extrude("Horizontal bar", s3d.rect(2.0 * HORIZONTAL_HALF_LENGTH, 2.0 * BAR_HALF_WIDTH), BAR_DEPTH)
vertical = s3d.at(s3d.extrude("Vertical bar", s3d.rect(2.0 * BAR_HALF_WIDTH, VERTICAL_TOP - VERTICAL_BOTTOM), BAR_DEPTH), x=-BAR_HALF_WIDTH, y=(VERTICAL_TOP + VERTICAL_BOTTOM) / 2.0)
right_tab = s3d.at(s3d.extrude("Right end tab", s3d.rect(END_TAB_LENGTH, END_TAB_WIDTH), BAR_DEPTH), x=END_TAB_X_RIGHT + END_TAB_LENGTH / 2.0, y=(5.0 + (-10.0)) / 2.0)
left_tab = s3d.at(s3d.extrude("Left end tab", s3d.rect(END_TAB_LENGTH, END_TAB_WIDTH), BAR_DEPTH), x=END_TAB_X_LEFT + END_TAB_LENGTH / 2.0, y=(5.0 + (-10.0)) / 2.0)
top_tab = s3d.at(s3d.extrude("Top end tab", s3d.rect(TOP_TAB_WIDTH, TOP_TAB_HEIGHT), BAR_DEPTH), x=TOP_TAB_X + TOP_TAB_WIDTH / 2.0, y=TOP_TAB_BOTTOM + TOP_TAB_HEIGHT / 2.0)
bottom_tab = s3d.at(s3d.extrude("Bottom end tab", s3d.rect(TOP_TAB_WIDTH, BOTTOM_TAB_HEIGHT), BAR_DEPTH), x=BOTTOM_TAB_X + TOP_TAB_WIDTH / 2.0, y=BOTTOM_TAB_BOTTOM + BOTTOM_TAB_HEIGHT / 2.0)
s3d.join(horizontal, vertical, right_tab, left_tab, top_tab, bottom_tab)