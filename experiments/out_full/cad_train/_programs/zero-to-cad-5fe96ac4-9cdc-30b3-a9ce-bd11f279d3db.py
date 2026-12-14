import sand3d as s3d

LID_OUTER_RADIUS = 35.0
LID_HEIGHT = 20.0
WALL_THICKNESS = 3.0
THREAD_MINOR_RADIUS = LID_OUTER_RADIUS - WALL_THICKNESS - 0.5
THREAD_DEPTH = 5.0
KNURL_HEIGHT = 2.0
KNURL_PITCH = 8.0
KNURL_COUNT = 12
TOP_CHAMFER = 1.0
KNURL_OVERLAP = 0.2

upper_inner_radius = LID_OUTER_RADIUS - WALL_THICKNESS
chamfer_inner_radius = upper_inner_radius + TOP_CHAMFER
chamfer_outer_radius = LID_OUTER_RADIUS - TOP_CHAMFER
profile = [
    (THREAD_MINOR_RADIUS, 0),
    (LID_OUTER_RADIUS, 0),
    (LID_OUTER_RADIUS, LID_HEIGHT - TOP_CHAMFER),
    (chamfer_outer_radius, LID_HEIGHT),
    (chamfer_inner_radius, LID_HEIGHT),
    (upper_inner_radius, LID_HEIGHT - TOP_CHAMFER),
    (upper_inner_radius, THREAD_DEPTH),
    (THREAD_MINOR_RADIUS, THREAD_DEPTH),
]
lid = s3d.revolve("Lid", profile)
ridge_width = KNURL_PITCH * 0.8
ridge_thickness = 1.0
ridge_center_radius = LID_OUTER_RADIUS - ridge_width / 2 + KNURL_OVERLAP
ridge = s3d.box("knurl", ridge_width, ridge_thickness, KNURL_HEIGHT)
ridges = s3d.at(ridge, z=KNURL_HEIGHT / 2, on=s3d.ring(KNURL_COUNT, ridge_center_radius))
s3d.join(lid, ridges)