import sand3d as s3d

PLATE_LENGTH = 120.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 2.0
PANEL_GAP = 7.0
RIB_WIDTH = 1.0
RIB_HEIGHT = 1.0
CENTER_RAIL_HEIGHT = 0.5
TAB_LENGTH = 6.0
TAB_WIDTH = 1.0
TAB_HEIGHT = 2.0
TAB_Y = -25.27

body = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ribs = s3d.at(s3d.box("rib", PLATE_LENGTH - PANEL_GAP, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 5, 0, 10), z=PLATE_THICKNESS)
rail = s3d.at(s3d.box("central rail", PANEL_GAP, PLATE_WIDTH, CENTER_RAIL_HEIGHT), z=PLATE_THICKNESS)
tabs = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), on=s3d.grid(2, 1, 60).move(y=TAB_Y), z=PLATE_THICKNESS)
s3d.join(body, ribs, rail, tabs)