import sand3d as s3d

WIDTH = 60
DEPTH = 59.99
HEIGHT = 32.5
WALL = 2
TAB_WIDTH = 12
TAB_DEPTH = 7

body = s3d.extrude("band", s3d.circle(WIDTH), HEIGHT)
inner = s3d.extrude("inner", s3d.circle(WIDTH - 2 * WALL), HEIGHT)
s3d.cut(body, inner)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_DEPTH, HEIGHT), x=-WIDTH / 2 + TAB_WIDTH / 2, y=0)
s3d.join(body, tab)
