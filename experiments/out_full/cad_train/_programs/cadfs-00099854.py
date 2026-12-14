import sand3d as s3d

PLATE_WIDTH = 350.0
PLATE_HEIGHT = 350.0
PLATE_DEPTH = 25.0
TAB_TOP_1 = -25.0
TAB_BOTTOM_1 = -50.4
TAB_TOP_2 = -75.8
TAB_BOTTOM_2 = -101.2

plate = s3d.box("Plate", PLATE_DEPTH, PLATE_WIDTH, PLATE_HEIGHT)
plate = s3d.at(plate, x=-PLATE_DEPTH / 2)
tab_1 = s3d.box("Tab_1", PLATE_DEPTH, PLATE_WIDTH, TAB_TOP_1 - TAB_BOTTOM_1)
tab_1 = s3d.at(tab_1, x=PLATE_DEPTH / 2, z=PLATE_HEIGHT / 2 + TAB_BOTTOM_1)
tab_2 = s3d.box("Tab_2", PLATE_DEPTH, PLATE_WIDTH, TAB_TOP_2 - TAB_BOTTOM_2)
tab_2 = s3d.at(tab_2, x=PLATE_DEPTH / 2, z=PLATE_HEIGHT / 2 + TAB_BOTTOM_2)
plate = s3d.join(plate, tab_1, tab_2)