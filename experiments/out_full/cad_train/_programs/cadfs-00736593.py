import sand3d as s3d

PLATE_WIDTH = 365.125
PLATE_HEIGHT = 190.5
PLATE_DEPTH = 31.75
TAB_WIDTH = 12.7
TAB_HEIGHT = 50.8
TAB_DEPTH = 12.7
TAB_Y_BOTTOM = 48.62

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
tab = s3d.box("Side tab", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH)
tabs = s3d.at(s3d.copy(tab), x=-(PLATE_WIDTH + TAB_WIDTH) / 2, y=TAB_Y_BOTTOM + TAB_HEIGHT / 2 - PLATE_HEIGHT / 2, z=PLATE_DEPTH - TAB_DEPTH)
other_tab = s3d.at(tab, x=(PLATE_WIDTH + TAB_WIDTH) / 2, y=TAB_Y_BOTTOM + TAB_HEIGHT / 2 - PLATE_HEIGHT / 2, z=PLATE_DEPTH - TAB_DEPTH)
s3d.join(plate, tabs, other_tab)