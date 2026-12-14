import sand3d as s3d

BASE_THICKNESS = 1.5875
RIM_HEIGHT = 1.5875
TOTAL_HEIGHT = BASE_THICKNESS + RIM_HEIGHT

# Measured outer and inset tray outline vertices, recentered on their bounding-box midpoint.
outer_profile = [
    (-0.89, 70.17),
    (55.48, 70.17),
    (54.54, -31.67),
    (-0.89, -70.17),
    (-55.48, -31.10),
    (-54.77, 70.17),
]
inner_profile = [
    (-0.89, 65.95),
    (51.49, 65.48),
    (50.36, -29.39),
    (-0.89, -64.99),
    (-51.25, -28.75),
    (-50.55, 66.23),
]

tray = s3d.extrude("ParametricTray", s3d.poly(outer_profile), TOTAL_HEIGHT)
s3d.pocket(tray, s3d.poly(inner_profile), depth=RIM_HEIGHT, on=tray.face("top"))