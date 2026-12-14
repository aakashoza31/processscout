import sand3d as s3d

BASE_SIDE = 18.0
RAISED_SIDE = 12.4
RAISED_HEIGHT = 4.0
SIDE_MARGIN = 2.8
SIDE_PANEL_HEIGHT = BASE_SIDE - 2.0 * SIDE_MARGIN
SIDE_PANEL_THICKNESS = 4.0

base = s3d.box("Base", BASE_SIDE, BASE_SIDE, BASE_SIDE)
top = s3d.at(s3d.box("TopBlock", RAISED_SIDE, RAISED_SIDE, RAISED_HEIGHT), z=BASE_SIDE)
panels_x = s3d.at(s3d.box("SidePanelX", SIDE_PANEL_THICKNESS, SIDE_PANEL_HEIGHT, SIDE_PANEL_HEIGHT), x=BASE_SIDE / 2.0 + SIDE_PANEL_THICKNESS / 2.0, z=SIDE_MARGIN)
panel_x_other = s3d.transform(s3d.copy(panels_x), mirror="x")
panels_y = s3d.at(s3d.box("SidePanelY", SIDE_PANEL_HEIGHT, SIDE_PANEL_THICKNESS, SIDE_PANEL_HEIGHT), y=BASE_SIDE / 2.0 + SIDE_PANEL_THICKNESS / 2.0, z=SIDE_MARGIN)
panel_y_other = s3d.transform(s3d.copy(panels_y), mirror="y")
s3d.join(base, top, panels_x, panel_x_other, panels_y, panel_y_other)