import sand3d as s3d

HALF_WIDTH = 16.0
HALF_DEPTH = 11.0
BASE_HEIGHT = 5.0
LONG_TAB_WIDTH = 5.5
SHORT_TAB_WIDTH = 2.5
CORNER_TAB_WIDTH = 2.0
TAB_HEIGHT = 2.0

solid = s3d.box("Main solid", 2 * HALF_WIDTH, 2 * HALF_DEPTH, BASE_HEIGHT)
for sx in (-1, 1):
    for sy in (-1, 1):
        x_edge = sx * HALF_WIDTH
        y_edge = sy * HALF_DEPTH
        strip_x = s3d.at(s3d.box("Corner strip X", SHORT_TAB_WIDTH, LONG_TAB_WIDTH, TAB_HEIGHT), x=x_edge - sx * SHORT_TAB_WIDTH / 2, y=y_edge - sy * LONG_TAB_WIDTH / 2, z=BASE_HEIGHT)
        strip_y = s3d.at(s3d.box("Corner strip Y", LONG_TAB_WIDTH, SHORT_TAB_WIDTH, TAB_HEIGHT), x=x_edge - sx * LONG_TAB_WIDTH / 2, y=y_edge - sy * SHORT_TAB_WIDTH / 2, z=BASE_HEIGHT)
        inset = s3d.at(s3d.box("Corner inset", CORNER_TAB_WIDTH, CORNER_TAB_WIDTH, TAB_HEIGHT), x=x_edge - sx * CORNER_TAB_WIDTH / 2, y=y_edge - sy * CORNER_TAB_WIDTH / 2, z=BASE_HEIGHT)
        s3d.join(solid, strip_x, strip_y, inset)