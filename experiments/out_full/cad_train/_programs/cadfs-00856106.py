import sand3d as s3d

WEB_X = 55.0
WEB_Y_TOP = 93.0
WEB_Y_BOTTOM = -103.0
WALL = 3.0
TOP_CORNER_RADIUS = 7.0
BOTTOM_CORNER_RADIUS = 27.0
TOP_RETURN_LENGTH = 45.0
BOTTOM_RETURN_LENGTH = 25.0
EXTRUSION_HEIGHT = 56.1

profile = s3d.poly([
    (-27.5, 115.0),
    (17.5, 115.0),
    s3d.arc(center=(17.5, 108.0), r=TOP_CORNER_RADIUS, start=90, end=0),
    (24.5, -88.0),
    s3d.arc(center=(-2.5, -88.0), r=BOTTOM_CORNER_RADIUS, start=0, end=-90),
    (-27.5, -115.0),
    (-27.5, -118.0),
    (-2.5, -118.0),
    s3d.arc(center=(-2.5, -88.0), r=BOTTOM_CORNER_RADIUS + WALL, start=-90, end=0),
    (27.5, 108.0),
    s3d.arc(center=(17.5, 108.0), r=TOP_CORNER_RADIUS + WALL, start=0, end=90),
    (-27.5, 118.0),
])
strip = s3d.extrude("Bent_strip", profile, EXTRUSION_HEIGHT)