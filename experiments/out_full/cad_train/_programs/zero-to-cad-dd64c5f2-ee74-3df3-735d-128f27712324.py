import sand3d as s3d

BASE_RADIUS = 20.0
BASE_THICKNESS = 10.0
ARM_LENGTH = 60.0
ARM_HEIGHT = 30.0
ARM_SWEEP = 15.0
TAB_WIDTH = 5.0
TAB_HEIGHT = 8.0

profile = s3d.poly([
    (0, 0),
    (BASE_RADIUS, 0),
    (BASE_RADIUS, BASE_THICKNESS),
    (BASE_RADIUS + TAB_WIDTH, BASE_THICKNESS),
    (BASE_RADIUS + TAB_WIDTH, BASE_THICKNESS + TAB_HEIGHT),
    s3d.arc(center=(65.0, -11.82), r=53.98, start=146.46, end=73.85),
    (BASE_RADIUS + ARM_LENGTH, BASE_THICKNESS + ARM_HEIGHT),
    (BASE_RADIUS + ARM_LENGTH, 0),
])
body = s3d.revolve("RevolvedProfile", profile)