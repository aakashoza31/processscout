import sand3d as s3d

PLATE_X = 80
PLATE_Y = 40
PLATE_T = 5
TAB_X = 30
TAB_Y = 20
TAB_T = 3
CORNER_R = 2

plate = s3d.extrude("plate", s3d.rect(PLATE_X, PLATE_Y, r=CORNER_R), PLATE_T)
tab = s3d.at(s3d.extrude("raised_tab", s3d.rect(TAB_X, TAB_Y, r=CORNER_R), TAB_T), y=PLATE_Y / 2 + TAB_Y / 4, z=PLATE_T)
s3d.join(plate, tab)