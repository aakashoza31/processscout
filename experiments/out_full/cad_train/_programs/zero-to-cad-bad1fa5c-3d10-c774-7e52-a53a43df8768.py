import sand3d as s3d

WIDTH = 30
DEPTH = 50
HEIGHT = 80
PANEL = 5
RAIL = 5
TAB_WIDTH = 9
TAB_HEIGHT = 14
TAB_DEPTH = 5
HOLE_D = 7
TAB_CENTER_X = PANEL / 2 + TAB_DEPTH / 2
TAB_CENTER_Z = HEIGHT / 2

panel = s3d.box("back panel", PANEL, DEPTH - 2 * RAIL, HEIGHT)
left_rail = s3d.at(s3d.box("left rail", WIDTH, RAIL, HEIGHT), y=-(DEPTH - RAIL) / 2)
right_rail = s3d.at(s3d.box("right rail", WIDTH, RAIL, HEIGHT), y=(DEPTH - RAIL) / 2)
body = s3d.join(panel, left_rail, right_rail)
tab = s3d.at(s3d.box("central lug", TAB_DEPTH, TAB_WIDTH, TAB_HEIGHT), x=TAB_CENTER_X, z=(HEIGHT - TAB_HEIGHT) / 2)
s3d.join(body, tab)
bore_frame = s3d.Frame((TAB_CENTER_X, 0, TAB_CENTER_Z), normal=(1, 0, 0))
s3d.hole(body, HOLE_D, depth=TAB_DEPTH, on=bore_frame)