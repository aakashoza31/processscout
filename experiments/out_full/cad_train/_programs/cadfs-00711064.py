import sand3d as s3d

HALF_INNER_TOP = 7.9
INNER_TOP_Y = 21.0
INNER_ARC_X = 12.55
INNER_ARC_Y = 8.22
INNER_ARC_MID_Y = -15.0
HALF_OUTER_TOP = 10.0
OUTER_TOP_Y = 23.96
OUTER_ARC_X = 15.8
OUTER_ARC_Y = 7.99
OUTER_ARC_MID_Y = -17.71
OUTER_CAP_MID_Y = 30.96
HOLE_Y = 27.46
HOLE_RADIUS = 1.75
BODY_HEIGHT = 6.0
FLOOR_THICKNESS = 1.0
FILLET_RADIUS = 1.0
RIM_FILLET_RADIUS = 2.5

outer = s3d.poly([
    (-OUTER_ARC_X, OUTER_ARC_Y),
    s3d.arc(through=(0, OUTER_ARC_MID_Y), to=(OUTER_ARC_X, OUTER_ARC_Y)),
    (HALF_OUTER_TOP, OUTER_TOP_Y),
    s3d.arc(through=(0, OUTER_CAP_MID_Y), to=(-HALF_OUTER_TOP, OUTER_TOP_Y)),
])
body = s3d.extrude("Tray", outer, BODY_HEIGHT)
inner = s3d.poly([
    (-INNER_ARC_X, INNER_ARC_Y),
    s3d.arc(through=(0, INNER_ARC_MID_Y), to=(INNER_ARC_X, INNER_ARC_Y)),
    (HALF_INNER_TOP, INNER_TOP_Y),
    (-HALF_INNER_TOP, INNER_TOP_Y),
])
cavity = s3d.at(s3d.extrude("Cavity", inner, BODY_HEIGHT), z=FLOOR_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_RADIUS * 2, on=(0, HOLE_Y))