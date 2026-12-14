import sand3d as s3d

END_Y = 52.3875
SHOULDER_Y = 40.9575
STEP_Y = 39.6875
WEB_END_Y = 38.4175
OUTER_TRANSITION_Y = 42.09
END_X = 2.54
ARC_END_X = 5.334
WEB_X = 2.794
STEP_INNER_X = 1.27
STEP_OUTER_X = 1.524
EXTRUSION_DEPTH = 38.1

# Rounded-to-hundredth sketch outline, shifted by half its width to centre x.
PROFILE_OUTLINE = [
    (-2.67, -END_Y), (-0.13, -END_Y), (-0.13, -42.09),
    s3d.arc(through=(1.89, -40.72), to=(2.67, -WEB_END_Y)),
    (2.67, WEB_END_Y),
    s3d.arc(through=(1.89, 40.72), to=(-0.13, 42.09)),
    (-0.13, END_Y), (-2.67, END_Y), (-2.67, SHOULDER_Y),
    s3d.arc(through=(-2.30, 40.06), to=(-1.40, STEP_Y)),
    (-1.14, STEP_Y),
    s3d.arc(through=(-0.24, 39.32), to=(0.13, WEB_END_Y)),
    (0.13, 0), (0.13, -WEB_END_Y),
    s3d.arc(through=(-0.24, -39.32), to=(-1.14, -STEP_Y)),
    (-1.40, -STEP_Y),
    s3d.arc(through=(-2.30, -40.06), to=(-2.67, -SHOULDER_Y)),
]
part = s3d.extrude("ProfileExtrusion", s3d.poly(PROFILE_OUTLINE), EXTRUSION_DEPTH)