import sand3d as s3d

BORE_RADIUS = 3.25
OUTER_RADIUS = 7.5
FLOOR_THICKNESS = 0.2
TOP_HEIGHT = 3.2

profile = s3d.poly([
    (0, 0),
    (0, FLOOR_THICKNESS),
    (BORE_RADIUS, FLOOR_THICKNESS),
    (BORE_RADIUS, TOP_HEIGHT),
    (OUTER_RADIUS, TOP_HEIGHT),
    s3d.arc(through=(5.61, 1.29), to=(BORE_RADIUS, 0)),
])
flange = s3d.revolve("Revolved flange", profile)
flange = s3d.transform(flange, rx=-90)