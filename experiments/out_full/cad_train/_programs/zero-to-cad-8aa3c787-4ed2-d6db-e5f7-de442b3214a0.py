import sand3d as s3d

PLATE_W = 80
PLATE_D = 60
TAB_W = 12
TAB_OUT = 12
THICKNESS = 8
HOLE_D = 20

plate = s3d.box("plate", PLATE_W, PLATE_D, THICKNESS)
tabs = s3d.box("tabs", TAB_W, TAB_OUT, THICKNESS)
tabs_x = s3d.at(s3d.copy(tabs), x=-(PLATE_W + TAB_OUT) / 2, y=0)
tabs_x2 = s3d.at(s3d.copy(tabs), x=(PLATE_W + TAB_OUT) / 2, y=0)
tabs_y = s3d.at(s3d.copy(tabs), x=0, y=-(PLATE_D + TAB_OUT) / 2, rz=90)
tabs_y2 = s3d.at(tabs, x=0, y=(PLATE_D + TAB_OUT) / 2, rz=90)
s3d.join(plate, tabs_x, tabs_x2, tabs_y, tabs_y2)
s3d.hole(plate, HOLE_D)