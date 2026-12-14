import sand3d as s3d

OUTER_RADIUS = 3.5
INNER_RADIUS = 2.7
BODY_HEIGHT = 8.0
TAB_WIDTH = 1.5
TAB_INNER_Y = 3.42
TAB_OUTER_Y = 5.42
TAB_HEIGHT = 4.0

body = s3d.extrude("body", s3d.circle(OUTER_RADIUS * 2), BODY_HEIGHT)
s3d.hole(body, INNER_RADIUS * 2)
tab_depth = TAB_OUTER_Y - TAB_INNER_Y
tab_center_y = (TAB_INNER_Y + TAB_OUTER_Y) / 2
forbidden = None
tab = s3d.box("tab", TAB_WIDTH, tab_depth, TAB_HEIGHT)
s3d.at(tab, y=tab_center_y)
tab_other = s3d.copy(tab)
s3d.at(tab_other, y=-tab_center_y)
s3d.join(body, tab, tab_other)