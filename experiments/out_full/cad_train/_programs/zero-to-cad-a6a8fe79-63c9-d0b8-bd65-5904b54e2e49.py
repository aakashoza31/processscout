import sand3d as s3d

PLATE_W = 80
PLATE_D = 40
PLATE_T = 4
TAB_W = 28
TAB_D = 10
TAB_T = 2
OVERLAP = 3
CORNER_R = 2
BEVEL = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_W, PLATE_D, r=CORNER_R), PLATE_T)
tab = s3d.extrude("tab", s3d.rect(TAB_W, TAB_D, r=0.8), TAB_T)
tab = s3d.at(tab, y=PLATE_D / 2 + TAB_D / 2 - OVERLAP)
s3d.join(plate, tab)
s3d.chamfer(plate, BEVEL, edges="top")