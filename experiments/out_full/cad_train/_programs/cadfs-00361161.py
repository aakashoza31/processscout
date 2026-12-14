import sand3d as s3d
BASE_WIDTH = 60.0
BASE_HEIGHT = 42.0
BASE_THICKNESS = 2.0
CORNER_RADIUS = 10.0
TAB_X = -41.0
TAB_INNER_X = -30.0
TAB_HALF_HEIGHT = 5.0
HOLE_CENTER_X = -36.0
HOLE_CENTER_Y = 0.0
HOLE_RADIUS = 2.75
RAISED_HEIGHT = 2.0
MESH_RESOLUTION = 0.22
SHIFT_X = 5.5
body = s3d.at(s3d.extrude("Body", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=CORNER_RADIUS), BASE_THICKNESS), x=SHIFT_X)
tab = s3d.at(s3d.extrude("Tab", s3d.rect(TAB_INNER_X - TAB_X, TAB_HALF_HEIGHT * 2, r=3.0), BASE_THICKNESS), x=(TAB_X + TAB_INNER_X) / 2 + SHIFT_X)
s3d.join(body, tab)
s3d.hole(body, HOLE_RADIUS * 2, on=(HOLE_CENTER_X + SHIFT_X, HOLE_CENTER_Y))
# Simplified smooth perimeter samples of the left wing, shifted with the plate.
LEFT_WING_OUTLINE = [(-19.01,13.89),(-15.40,5.33),(-7.72,-3.50),(-2.07,-4.38),(2.61,1.09),(4.29,12.48),(3.58,19.24),(-2.42,15.92),(-12.31,13.27)]
# Smooth perimeter samples of the right wing, shifted with the plate.
RIGHT_WING_OUTLINE = [(6.77,16.08),(5.50,7.12),(6.42,-1.83),(8.41,-6.38),(12.39,-8.52),(17.51,-7.24),(21.06,-3.82),(25.33,1.72),(29.26,8.69),(25.33,8.55),(16.37,10.39)]
left_wing = s3d.extrude("Left Wing", s3d.spline(LEFT_WING_OUTLINE, closed=True), RAISED_HEIGHT + 0.05, on=s3d.Frame((0,0,BASE_THICKNESS - 0.05)))
right_wing = s3d.extrude("Right Wing", s3d.spline(RIGHT_WING_OUTLINE, closed=True), RAISED_HEIGHT + 0.05, on=s3d.Frame((0,0,BASE_THICKNESS - 0.05)))
s3d.join(body, left_wing, right_wing)
letters = s3d.extrude("GEMMA", s3d.text("GEMMA", 7.0), RAISED_HEIGHT + 0.05, on=s3d.Frame((-19.5,15.0,BASE_THICKNESS - 0.05)))
s3d.join(body, letters)