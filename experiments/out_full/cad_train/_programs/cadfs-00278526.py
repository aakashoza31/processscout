import sand3d as s3d

LENGTH = 246
THICKNESS = 7
HEIGHT = 29
END_HALF = 14.5
MID_HALF = 9

outline = s3d.poly([
    (-LENGTH / 2, -END_HALF),
    (-LENGTH / 2, END_HALF),
    (-75, END_HALF),
    (-62, 12),
    (-45, 10),
    (0, MID_HALF),
    (45, 10),
    (62, 12),
    (75, END_HALF),
    (LENGTH / 2, END_HALF),
    (LENGTH / 2, -END_HALF),
    (75, -END_HALF),
    (62, -12),
    (45, -10),
    (0, -MID_HALF),
    (-45, -10),
    (-62, -12),
    (-75, -END_HALF),
])
strip = s3d.extrude("strip", outline, THICKNESS, both=True)
strip = s3d.transform(strip, rx=90)
s3d.transform(strip, y=THICKNESS / 2)