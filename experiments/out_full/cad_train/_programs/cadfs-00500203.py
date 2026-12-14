import sand3d as s3d

WIDTH = 90.0
HEIGHT = 89.15
CORNER_RADIUS = 15.0
WALL_HEIGHT = 25.0
SHELL_THICKNESS = 2.5
NOTCH_Y = 35.36
NOTCH_LOWER_Y = 20.36

profile = s3d.poly([
    (-45.0, -HEIGHT / 2), (-30.0, -HEIGHT / 2),
    s3d.arc(center=(-30.0, -HEIGHT / 2 + CORNER_RADIUS), r=CORNER_RADIUS, start=270, end=360),
    (-15.0, (NOTCH_LOWER_Y - HEIGHT / 2)),
    s3d.arc(center=(0.0, NOTCH_LOWER_Y - HEIGHT / 2), r=CORNER_RADIUS, start=180, end=90),
    (15.0, NOTCH_Y - HEIGHT / 2), (15.0, -HEIGHT / 2),
    (45.0, -HEIGHT / 2), (45.0, HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(30.0, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-30.0, HEIGHT / 2),
    s3d.arc(center=(-30.0, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
    (-45.0, -HEIGHT / 2)
])
tray = s3d.extrude("Tray", profile, WALL_HEIGHT)
tray = s3d.shell(tray, SHELL_THICKNESS, open="top")