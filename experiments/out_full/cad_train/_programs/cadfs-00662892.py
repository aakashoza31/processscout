import sand3d as s3d

WIDTH = 203.2
SHOULDER_X = 50.8
SHOULDER_Y = 50.8
TOP_Y = 101.6
BUMP_RADIUS = 25.4
OFFSET_DISTANCE = 25.4
EXTRUSION_DEPTH = 43.942

profile = s3d.poly([
    (BUMP_RADIUS, TOP_Y),
    s3d.arc(center=(0, TOP_Y), r=BUMP_RADIUS, start=0, end=180),
    (-BUMP_RADIUS, TOP_Y),
    (-WIDTH / 2 + SHOULDER_X, TOP_Y),
    (-WIDTH / 2, SHOULDER_Y),
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, SHOULDER_Y),
    (WIDTH / 2 - SHOULDER_X, TOP_Y),
])
profile = s3d.transform(s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH), z=0)