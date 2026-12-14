import sand3d as s3d

LEFT_X = -54.07
RIGHT_X = 17.05
TOP_Y = 22.0
BOTTOM_Y = -56.74
DEPTH = 25.4
WALL = 2.54
TAB_DEPTH = 0.7874
TAB_HEIGHT = 17.37

RADIUS = (RIGHT_X - LEFT_X) / 2
CENTER_X = (LEFT_X + RIGHT_X) / 2
INNER_RADIUS = RADIUS - WALL
OUTER_HEIGHT = TOP_Y - BOTTOM_Y + 2 * RADIUS
INNER_HEIGHT = OUTER_HEIGHT - 4 * WALL
Y_CENTER = (TOP_Y + BOTTOM_Y) / 2

body = s3d.extrude("capsule_shell", s3d.rect(2 * RADIUS, OUTER_HEIGHT, r=RADIUS), DEPTH)
inner = s3d.extrude("inner", s3d.rect(2 * INNER_RADIUS, INNER_HEIGHT, r=INNER_RADIUS), DEPTH)
s3d.cut(body, inner)
tab = s3d.at(s3d.box("reinforcing_tab", TAB_DEPTH, TAB_HEIGHT, DEPTH), x=RADIUS + TAB_DEPTH / 2, y=TOP_Y - Y_CENTER - TAB_HEIGHT / 2)
s3d.join(body, tab)
s3d.at(body, x=0, y=0, z=0)
