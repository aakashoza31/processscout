import sand3d as s3d

PLATE_WIDTH = 130.0
PLATE_HEIGHT = 114.0
PLATE_THICKNESS = 3.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 114.0 - 111.5
TAB_DEPTH = 5.0
TAB_INSET_FROM_RIGHT = 20.0
CUT_WIDTH = 4.0
CUT_HEIGHT = 7.5
CUT_DEPTH = 25.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
left_tab = s3d.at(s3d.extrude("left tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), TAB_DEPTH), x=-PLATE_WIDTH / 2 + TAB_WIDTH / 2, y=PLATE_HEIGHT / 2 - TAB_HEIGHT / 2, z=PLATE_THICKNESS)
right_tab = s3d.at(s3d.extrude("right tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), TAB_DEPTH), x=PLATE_WIDTH / 2 - TAB_INSET_FROM_RIGHT / 2, y=PLATE_HEIGHT / 2 - TAB_HEIGHT / 2, z=PLATE_THICKNESS)
s3d.join(plate, left_tab, right_tab)