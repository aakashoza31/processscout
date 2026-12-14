import sand3d as s3d

BASE_WIDTH = 232.35
BASE_DEPTH = 151.86
BASE_THICKNESS = 2.54
RIB_Y_MIN = -59.54
RIB_Y_MAX = 58.5
RIB_HEIGHT = 1.524

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
rib_y = (RIB_Y_MIN + RIB_Y_MAX) / 2
rib_length = RIB_Y_MAX - RIB_Y_MIN
# Sketch-measured x intervals for the three ribs, rounded to 0.01 mm.
RIB_X_INTERVALS = [
    (-96.26, -82.36),
    (-10.17, 9.96),
    (86.30, 99.16),
]
for rib_min, rib_max in RIB_X_INTERVALS:
    rib_width = rib_max - rib_min
    rib = s3d.box("Rib", rib_width, rib_length, RIB_HEIGHT)
    rib = s3d.at(rib, x=(rib_min + rib_max) / 2, y=rib_y, z=BASE_THICKNESS)
    s3d.join(base, rib)