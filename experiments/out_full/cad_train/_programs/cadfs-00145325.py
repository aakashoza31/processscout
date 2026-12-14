import sand3d as s3d

BAR = 50.8
DEPTH = 50.8
LEFT = -254.0
RIGHT = 203.2
CENTER_X = 0.0
LEFT_BOTTOM_INNER = -50.8
RIGHT_BOTTOM_INNER = 152.4
TOP = 124.27
BOTTOM = -332.93
CENTER_TOP = 22.67
TOP_BAR_BOTTOM = TOP - BAR
CENTER_BOTTOM = CENTER_TOP - BAR
BOTTOM_BAR_TOP = BOTTOM + BAR
X_ORIGIN = (LEFT + RIGHT) / 2
Y_ORIGIN = (BOTTOM + TOP) / 2

upper = s3d.at(s3d.box("upper horizontal bar", RIGHT - LEFT, BAR, DEPTH), x=(LEFT + RIGHT) / 2 - X_ORIGIN, y=(TOP_BAR_BOTTOM + TOP) / 2 - Y_ORIGIN)
left = s3d.at(s3d.box("left vertical bar", BAR, TOP - BOTTOM, DEPTH), x=(LEFT + LEFT + BAR) / 2 - X_ORIGIN, y=(BOTTOM + TOP) / 2 - Y_ORIGIN)
right = s3d.at(s3d.box("right vertical bar", BAR, TOP - BOTTOM, DEPTH), x=(RIGHT - BAR / 2) - X_ORIGIN, y=(BOTTOM + TOP) / 2 - Y_ORIGIN)
lower_right = s3d.at(s3d.box("lower right bar", RIGHT - CENTER_X, BAR, DEPTH), x=(CENTER_X + RIGHT) / 2 - X_ORIGIN, y=(BOTTOM + BOTTOM_BAR_TOP) / 2 - Y_ORIGIN)
lower_left = s3d.at(s3d.box("lower left bar", LEFT_BOTTOM_INNER - LEFT, BAR, DEPTH), x=(LEFT + LEFT_BOTTOM_INNER) / 2 - X_ORIGIN, y=(BOTTOM + BOTTOM_BAR_TOP) / 2 - Y_ORIGIN)
middle = s3d.at(s3d.box("middle horizontal bar", RIGHT - LEFT, BAR, DEPTH), x=(LEFT + RIGHT) / 2 - X_ORIGIN, y=(CENTER_BOTTOM + CENTER_TOP) / 2 - Y_ORIGIN)
s3d.join(upper, left, right, lower_right, lower_left, middle)