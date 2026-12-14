import sand3d as s3d

BASE_RADIUS = 26
MIDDLE_RADIUS = 22.5
TOP_RADIUS = 15
BASE_THICKNESS = 2
MIDDLE_THICKNESS = 4
TOP_THICKNESS = 5
TAB_Y_MIN = -1.9
TAB_Y_MAX = 2.5
TAB_WIDTH_Y = TAB_Y_MAX - TAB_Y_MIN
TAB_CENTER_Y = (TAB_Y_MIN + TAB_Y_MAX) / 2
TAB_Z_BOTTOM = BASE_THICKNESS + MIDDLE_THICKNESS - 2
TAB_THICKNESS_Z = 2
TAB_X_INTERVALS = [(-24.01, -22.35), (22.42, 23.84)]

part = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_THICKNESS)
middle = s3d.at(s3d.cylinder("Middle", MIDDLE_RADIUS * 2, MIDDLE_THICKNESS), z=BASE_THICKNESS)
top = s3d.at(s3d.cylinder("Top", TOP_RADIUS * 2, TOP_THICKNESS), z=BASE_THICKNESS + MIDDLE_THICKNESS)
s3d.join(part, middle, top)
for x_min, x_max in TAB_X_INTERVALS:
    tab = s3d.box("Tab", x_max - x_min, TAB_WIDTH_Y, TAB_THICKNESS_Z)
    tab = s3d.at(tab, x=(x_min + x_max) / 2, y=TAB_CENTER_Y, z=TAB_Z_BOTTOM)
    s3d.join(part, tab)