import sand3d as s3d

X_LEFT = -33.57
X_RIGHT = 42.63
Y_BOTTOM = 0.0
Y_TOP = 32.96
X_INNER_LEFT = -19.53
X_INNER_RIGHT = 28.58
Y_INNER_BOTTOM = 4.3434
Y_INNER_SIDE = 11.4554
X_LEFT_SIDE = -26.64
X_RIGHT_SIDE = 35.69
Y_SIDE_TOP = 33.18
EXTRUSION_DEPTH = 4876.8

# Arc centre, radius and angles describe the four measured rounded transitions in the centred outline.
PROFILE_ARC_RUNS = [
    (-38.10, -17.81),
    (38.10, -17.81),
    (38.10, 15.15),
    s3d.arc(center=(35.71, 15.15), r=2.50, start=0, end=90),
    (31.17, 15.37),
    (31.17, -6.35),
    s3d.arc(center=(29.08, -6.35), r=5.49, start=0, end=-90),
    (24.05, -13.47),
    (-24.05, -13.47),
    s3d.arc(center=(-29.08, -6.35), r=5.49, start=-90, end=-180),
    (-31.17, 15.37),
    s3d.arc(center=(-35.71, 15.15), r=2.50, start=90, end=180),
]
profile = s3d.poly(PROFILE_ARC_RUNS)
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)