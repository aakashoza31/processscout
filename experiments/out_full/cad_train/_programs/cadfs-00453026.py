import sand3d as s3d

WIDTH = 150
HEIGHT = 500
NOTCH_START_X = 25
NOTCH_END_X = 125
NOTCH_MID_X = 75
NOTCH_MID_Y = 50.26
EXTRUSION_DEPTH = 18

profile = s3d.poly([
    (0, 0),
    s3d.arc(center=(75, -6.169), r=56.428, start=173.73, end=6.27),
    (150, 0),
    (150, 500),
    (0, 500),
])
plate = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(plate, x=-75, y=-250)