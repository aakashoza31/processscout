import sand3d as s3d

HALF_WIDTH = 25.0
END_CENTER = 55.0
OUTER_RADIUS = HALF_WIDTH
RIM_WIDTH = 3.0
INNER_RADIUS = OUTER_RADIUS - RIM_WIDTH
BASE_THICKNESS = 3.0
RIM_HEIGHT = 6.0
TOTAL_HEIGHT = BASE_THICKNESS + RIM_HEIGHT
POCKET_RADIUS = 16.5
POCKET_DEPTH = 1.0

outer_profile = s3d.poly([
    s3d.arc(center=(0, END_CENTER), r=OUTER_RADIUS, start=0, end=180),
    s3d.arc(center=(0, -END_CENTER), r=OUTER_RADIUS, start=180, end=360),
])
tray = s3d.extrude("Capsule tray", outer_profile, TOTAL_HEIGHT)
inner_profile = s3d.poly([
    s3d.arc(center=(0, END_CENTER), r=INNER_RADIUS, start=0, end=180),
    s3d.arc(center=(0, -END_CENTER), r=INNER_RADIUS, start=180, end=360),
])
cavity = s3d.extrude("Cavity", inner_profile, RIM_HEIGHT + 1.0)
s3d.at(cavity, z=BASE_THICKNESS)
s3d.cut(tray, cavity)
s3d.hole(tray, POCKET_RADIUS * 2, depth=POCKET_DEPTH, on=(0, 0, BASE_THICKNESS))