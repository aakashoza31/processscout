import sand3d as s3d

WIDTH = 95.25
BASE_HEIGHT = 76.2
LENGTH = 608.0125
EXTRUSION_OFFSET = 25.4
NOTCH_DEPTH = 38.1
NOTCH_TWO_START = 334.9625
NOTCH_TWO_END = 430.2125

low_height = BASE_HEIGHT - NOTCH_DEPTH
profile = s3d.poly([
    (-LENGTH / 2, 0),
    (LENGTH / 2, 0),
    (LENGTH / 2, BASE_HEIGHT),
    (NOTCH_TWO_END - LENGTH / 2, BASE_HEIGHT),
    (NOTCH_TWO_END - LENGTH / 2, low_height),
    (NOTCH_TWO_START - LENGTH / 2, low_height),
    (NOTCH_TWO_START - LENGTH / 2, BASE_HEIGHT),
    (WIDTH - LENGTH / 2, BASE_HEIGHT),
    (WIDTH - LENGTH / 2, low_height),
    (-LENGTH / 2, low_height),
    (-LENGTH / 2, BASE_HEIGHT),
])
part = s3d.extrude("stepped_extrusion", profile, WIDTH, both=True)
s3d.transform(part, rx=90, rz=90)