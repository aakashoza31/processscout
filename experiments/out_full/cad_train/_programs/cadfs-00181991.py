import sand3d as s3d

PLATE_WIDTH = 309.0
PLATE_HEIGHT = 378.0
PLATE_THICKNESS = 2.0
TAB_REACH = 25.0
TAB_HEIGHT = 25.0
TAB_CORNER_RADIUS = 5.0
HOLE_RADIUS = 5.0

plate = s3d.extrude("sheet", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)

# Tabs sit flush with the plate ends; their outermost 5 mm corner is rounded.
tab_profile = s3d.poly([(-TAB_REACH / 2, -TAB_HEIGHT / 2), (TAB_REACH / 2 - TAB_CORNER_RADIUS, -TAB_HEIGHT / 2), (TAB_REACH / 2, -TAB_HEIGHT / 2 + TAB_CORNER_RADIUS), (TAB_REACH / 2, TAB_HEIGHT / 2), (-TAB_REACH / 2, TAB_HEIGHT / 2)])
tabs = s3d.extrude("tabs", tab_profile, PLATE_THICKNESS)
tabs = s3d.at(tabs, x=PLATE_WIDTH / 2 + TAB_REACH / 2 - TAB_CORNER_RADIUS / 2, y=-PLATE_HEIGHT / 2 + TAB_HEIGHT / 2)
left_tabs = s3d.transform(s3d.copy(tabs), mirror="x")
top_tabs = s3d.transform(s3d.copy(tabs), y=PLATE_HEIGHT - TAB_HEIGHT)
top_left_tabs = s3d.transform(s3d.copy(left_tabs), y=PLATE_HEIGHT - TAB_HEIGHT)
s3d.join(plate, tabs, left_tabs, top_tabs, top_left_tabs)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, PLATE_WIDTH + 2 * (TAB_REACH - 13.0), PLATE_HEIGHT - 25.0))