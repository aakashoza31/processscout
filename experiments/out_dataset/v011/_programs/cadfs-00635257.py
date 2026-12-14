import sand3d as s3d

PANEL_X = 321.45
START_EDGE = 127.0
TOP_Y = 352.74
LOWER_Y = 251.14
OFFSET_DISTANCE = 25.4
THICKNESS = 3.175

panel = s3d.extrude("Panel", s3d.poly([
    (PANEL_X / 2, -TOP_Y / 2),
    (PANEL_X / 2, START_EDGE - TOP_Y / 2),
    (-PANEL_X / 2, TOP_Y / 2),
    (-PANEL_X / 2, LOWER_Y - TOP_Y / 2),
]), THICKNESS)
