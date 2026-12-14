import sand3d as s3d

LENGTH = 99
WIDTH = 40
PLATE_LENGTH = 80
THICKNESS = 5.5
TAB_WIDTH = 5
TAB_GAP = 3
TAB_LENGTH = 19
HOLE_D = 4
HOLE_X = 10
HOLE_Y = 3
CORNER_R = 2

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, WIDTH, r=CORNER_R), THICKNESS)
s3d.hole(plate, HOLE_D, on=(HOLE_X, HOLE_Y))
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), THICKNESS)
tab_a = s3d.at(s3d.copy(tab), x=-PLATE_LENGTH / 2 - TAB_LENGTH / 2, y=-TAB_WIDTH / 2 - TAB_GAP / 2)
tab_b = s3d.at(tab, x=-PLATE_LENGTH / 2 - TAB_LENGTH / 2, y=TAB_WIDTH / 2 + TAB_GAP / 2)
s3d.join(plate, tab_a, tab_b)