import sand3d as s3d

HALF_WIDTH = 24.88
BEAM_HALF_HEIGHT = 1.72
LEG_INNER_X = 19.88
LEG_BOTTOM_Y = -18.28
LEG_INNER_TOP_Y = -2.13
LEFT_START_X = 0.116
INNER_START_X = 6.44
OUTER_CAP_X = 7.37
INNER_CAP_X = 12.38
CAP_Y = 14.84
EXTRUSION_DEPTH = 7
Y_CENTRE = (LEG_BOTTOM_Y + CAP_Y) / 2

beam_profile = s3d.poly([
    (-HALF_WIDTH, LEG_BOTTOM_Y - Y_CENTRE),
    (-LEG_INNER_X, LEG_BOTTOM_Y - Y_CENTRE),
    (-LEG_INNER_X, LEG_INNER_TOP_Y - Y_CENTRE),
    (-LEG_INNER_X, -BEAM_HALF_HEIGHT - Y_CENTRE),
    (LEG_INNER_X, -BEAM_HALF_HEIGHT - Y_CENTRE),
    (LEG_INNER_X, LEG_INNER_TOP_Y - Y_CENTRE),
    (LEG_INNER_X, LEG_BOTTOM_Y - Y_CENTRE),
    (HALF_WIDTH, LEG_BOTTOM_Y - Y_CENTRE),
    (HALF_WIDTH, BEAM_HALF_HEIGHT - Y_CENTRE),
    (-HALF_WIDTH, BEAM_HALF_HEIGHT - Y_CENTRE),
])
beam = s3d.extrude("SupportBeam", beam_profile, EXTRUSION_DEPTH)

left_profile = s3d.poly([
    (LEFT_START_X, BEAM_HALF_HEIGHT - Y_CENTRE),
    s3d.spline([
        (-INNER_START_X, BEAM_HALF_HEIGHT - Y_CENTRE),
        (-INNER_CAP_X, CAP_Y - Y_CENTRE),
    ], tangents=((-14.0, 10.8), (0.635, 15.68))),
    (-OUTER_CAP_X, CAP_Y - Y_CENTRE),
    s3d.spline([
        (-OUTER_CAP_X, CAP_Y - Y_CENTRE),
        (LEFT_START_X, BEAM_HALF_HEIGHT - Y_CENTRE),
    ], tangents=((0, -15.12), (16.86, -9.68))),
])
left = s3d.extrude("LeftProng", left_profile, EXTRUSION_DEPTH)
right = s3d.transform(s3d.copy(left), mirror="x")
s3d.join(beam, left, right)