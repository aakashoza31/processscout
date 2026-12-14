import sand3d as s3d

HALF_LENGTH = 59.69
HALF_WIDTH = 31.369
BASE_HEIGHT = 12.7
EMBOSS_HEIGHT = 1.27

base = s3d.extrude("Base", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), BASE_HEIGHT)
# The ten measured vertices of the small embossed star mark, rounded to 0.01 mm.
mark_points = [
    (-55.63, 30.42),
    (-56.15, 28.79),
    (-57.87, 28.79),
    (-56.48, 27.79),
    (-57.01, 26.16),
    (-55.63, 27.17),
    (-54.24, 26.16),
    (-54.77, 27.79),
    (-53.39, 28.79),
    (-55.10, 28.79),
]
mark = s3d.extrude("Emboss", s3d.poly(mark_points), EMBOSS_HEIGHT, on=base.face("top"))
s3d.join(base, mark)