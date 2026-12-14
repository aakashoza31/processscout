import sand3d as s3d

X_LEFT = -25.94
X_INNER_RIGHT = 10.06
X_OUTER_RIGHT = 18.06
Y_CENTER = -6.33
CENTRAL_HALF_HEIGHT = 11.95
INNER_TOP_SLOPE = 0.5
OUTER_RISE = 14.25
OUTER_DROP = 18.8
EXTRUSION_DEPTH = 400.0
CHAMFER_WIDTH = 1.0

outer_run = X_OUTER_RIGHT - X_LEFT
y_inner_top_left = Y_CENTER + CENTRAL_HALF_HEIGHT
y_inner_bottom_left = Y_CENTER - CENTRAL_HALF_HEIGHT
y_inner_top_right = y_inner_top_left + INNER_TOP_SLOPE
y_inner_bottom_right = y_inner_bottom_left - INNER_TOP_SLOPE
y_outer_top_left = y_inner_top_left + OUTER_RISE
y_outer_top_right = y_outer_top_left + outer_run * (18.8 / 44.0)
y_outer_bottom_right = Y_CENTER - 45.0
y_outer_bottom_left = y_outer_bottom_right + outer_run * (18.8 / 44.0)
profile = s3d.poly([
    (X_LEFT, y_outer_top_left),
    (X_OUTER_RIGHT, y_outer_top_right),
    (X_OUTER_RIGHT, y_outer_bottom_right),
    (X_LEFT, y_outer_bottom_left),
    (X_LEFT, y_inner_bottom_left),
    (X_INNER_RIGHT, y_inner_bottom_right),
    (X_INNER_RIGHT, y_inner_top_right),
    (X_LEFT, y_inner_top_left),
])
beam = s3d.extrude("parametric_beam", profile, EXTRUSION_DEPTH)
s3d.chamfer(beam, CHAMFER_WIDTH, edges="side", angle=30)