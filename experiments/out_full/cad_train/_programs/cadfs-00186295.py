import sand3d as s3d

PLATE_WIDTH = 120.0
PLATE_HEIGHT = PLATE_WIDTH
THICKNESS = 2.92
TAB_PROJECTION = THICKNESS
SIDE_TAB_HEIGHT = 15.0
SIDE_TAB_OFFSET = 15.0
TOP_TAB_WIDTH = 15.0
HOLE_RADIUS = 55.0

plate = s3d.extrude("Parametric_Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)

def side_tabs(y):
    tab = s3d.at(s3d.box("Side_Tab", TAB_PROJECTION, SIDE_TAB_HEIGHT, THICKNESS), x=PLATE_WIDTH / 2 + TAB_PROJECTION / 2, y=y)
    other = s3d.transform(s3d.copy(tab), mirror="x")
    s3d.join(plate, tab, other)

side_tabs(-SIDE_TAB_OFFSET - SIDE_TAB_HEIGHT / 2)
side_tabs(SIDE_TAB_OFFSET + SIDE_TAB_HEIGHT / 2)

end_tab = s3d.at(s3d.box("End_Tab", TOP_TAB_WIDTH, TAB_PROJECTION, THICKNESS), y=PLATE_HEIGHT / 2 + TAB_PROJECTION / 2)
end_tab_other = s3d.transform(s3d.copy(end_tab), mirror="y")
s3d.join(plate, end_tab, end_tab_other)
s3d.hole(plate, HOLE_RADIUS * 2)