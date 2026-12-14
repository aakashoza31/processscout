import sand3d as s3d

BOTTOM_RADIUS = 24.4
BOTTOM_HEIGHT = 0.0
WALL_BASE_RADIUS = 26.18
WALL_BASE_HEIGHT = 10.0

# Radial-height coordinates traced from the revolved funnel cross-section, rounded to 0.01 mm.
PROFILE_POINTS = [
    (0.0, 0.0),
    (24.40, 0.0),
    s3d.arc(through=(28.99, 1.45), to=(31.92, 5.26)),
    (55.05, 68.83),
    s3d.arc(through=(54.23, 70.0), to=(53.41, 69.42)),
    (33.69, 15.26),
    s3d.arc(through=(30.76, 11.45), to=(26.18, 10.0)),
    (0.0, 10.0),
]
profile = s3d.poly(PROFILE_POINTS)
s3d.revolve("Revolved funnel", profile)