import sand3d as s3d

LENGTH = 8000
PEAK_X = LENGTH / 2
PEAK_Y = 1000
INNER_START_X = 206.16
INNER_PEAK_Y = 948.46
INNER_END_X = 7793.84
DEPTH = 12200

profile = s3d.poly([
    (-LENGTH / 2, -PEAK_Y / 2),
    (INNER_START_X - LENGTH / 2, -PEAK_Y / 2),
    (PEAK_X - LENGTH / 2, INNER_PEAK_Y - PEAK_Y / 2),
    (INNER_END_X - LENGTH / 2, -PEAK_Y / 2),
    (LENGTH / 2, -PEAK_Y / 2),
    (PEAK_X - LENGTH / 2, PEAK_Y / 2),
])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)