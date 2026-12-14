import sand3d as s3d

OUTER_X = 57.5
OUTER_Y = 50.0
INNER_X = 47.5
INNER_Y = 40.0
BASE_HEIGHT = 1.0
RAISED_HEIGHT = 2.0
CORNER_CHAMFER = 9.0

base = s3d.box("base", OUTER_X, OUTER_Y, BASE_HEIGHT)
raised_profile = s3d.poly([
    (-INNER_X / 2 + CORNER_CHAMFER, -INNER_Y / 2),
    ( INNER_X / 2 - CORNER_CHAMFER, -INNER_Y / 2),
    ( INNER_X / 2, -INNER_Y / 2 + CORNER_CHAMFER),
    ( INNER_X / 2, INNER_Y / 2 - CORNER_CHAMFER),
    ( INNER_X / 2 - CORNER_CHAMFER, INNER_Y / 2),
    (-INNER_X / 2 + CORNER_CHAMFER, INNER_Y / 2),
    (-INNER_X / 2, INNER_Y / 2 - CORNER_CHAMFER),
    (-INNER_X / 2, -INNER_Y / 2 + CORNER_CHAMFER),
])
raised = s3d.extrude("raised plate", raised_profile, RAISED_HEIGHT)
s3d.at(raised, z=BASE_HEIGHT)