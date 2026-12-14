import sand3d as s3d

X_MIN = -30.75
X_MAX = 31.75
Y_MIN = -17.75
Y_MAX = 18.75
PLATE_THICKNESS = 7.0
OUTER_CORNER_RADIUS = 2.5
WINDOW_X_MIN = 5.25
WINDOW_X_MAX = 30.25
WINDOW_Y_MIN = -6.0
WINDOW_Y_MAX = 7.0
SMALL_HOLE_X_MIN = -26.25
SMALL_HOLE_X_MAX = -22.25
SMALL_HOLE_Y_TOP_MIN = 7.25
SMALL_HOLE_Y_TOP_MAX = 10.25
SMALL_HOLE_Y_BOTTOM_MIN = -9.25
SMALL_HOLE_Y_BOTTOM_MAX = -6.25
EDGE_SLOT_X_MIN = -29.5
EDGE_SLOT_X_MAX = -28.25
EDGE_SLOT_Y_MIN = -4.75
EDGE_SLOT_Y_MAX = 3.75

PLATE_WIDTH = X_MAX - X_MIN
PLATE_HEIGHT = Y_MAX - Y_MIN
PLATE_CX = (X_MIN + X_MAX) / 2
PLATE_CY = (Y_MIN + Y_MAX) / 2
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
plate = s3d.at(plate, x=PLATE_CX, y=PLATE_CY)

window = s3d.extrude("window tool", s3d.rect(WINDOW_X_MAX - WINDOW_X_MIN, WINDOW_Y_MAX - WINDOW_Y_MIN), PLATE_THICKNESS + 2)
window = s3d.at(window, x=(WINDOW_X_MIN + WINDOW_X_MAX) / 2, y=(WINDOW_Y_MIN + WINDOW_Y_MAX) / 2, z=-1)
s3d.cut(plate, window)

small_top = s3d.extrude("small top tool", s3d.rect(SMALL_HOLE_X_MAX - SMALL_HOLE_X_MIN, SMALL_HOLE_Y_TOP_MAX - SMALL_HOLE_Y_TOP_MIN), PLATE_THICKNESS + 2)
small_top = s3d.at(small_top, x=(SMALL_HOLE_X_MIN + SMALL_HOLE_X_MAX) / 2, y=(SMALL_HOLE_Y_TOP_MIN + SMALL_HOLE_Y_TOP_MAX) / 2, z=-1)
s3d.cut(plate, small_top)

small_bottom = s3d.extrude("small bottom tool", s3d.rect(SMALL_HOLE_X_MAX - SMALL_HOLE_X_MIN, SMALL_HOLE_Y_BOTTOM_MAX - SMALL_HOLE_Y_BOTTOM_MIN), PLATE_THICKNESS + 2)
small_bottom = s3d.at(small_bottom, x=(SMALL_HOLE_X_MIN + SMALL_HOLE_X_MAX) / 2, y=(SMALL_HOLE_Y_BOTTOM_MIN + SMALL_HOLE_Y_BOTTOM_MAX) / 2, z=-1)
s3d.cut(plate, small_bottom)

edge_slot = s3d.extrude("edge slot tool", s3d.rect(EDGE_SLOT_X_MAX - EDGE_SLOT_X_MIN, EDGE_SLOT_Y_MAX - EDGE_SLOT_Y_MIN), PLATE_THICKNESS + 2)
edge_slot = s3d.at(edge_slot, x=(EDGE_SLOT_X_MIN + EDGE_SLOT_X_MAX) / 2, y=(EDGE_SLOT_Y_MIN + EDGE_SLOT_Y_MAX) / 2, z=-1)
s3d.cut(plate, edge_slot)