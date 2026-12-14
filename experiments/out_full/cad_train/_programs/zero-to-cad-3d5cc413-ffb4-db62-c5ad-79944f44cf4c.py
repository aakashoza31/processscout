import sand3d as s3d

PROFILE_HALF_WIDTH = 1
PROFILE_HALF_HEIGHT = 0.5
PATH_X_START = 0
PATH_Y_START = 0
PATH_X_CORNER = 0
PATH_Y_CORNER = 10
PATH_X_END = 20
PATH_Y_END = 10

# Offset-triangle miter vertices, translated by the bounds midpoint so the profile is centred; coordinates are rounded to 0.01 mm.
outer = s3d.poly([(-12.62, -6.31), (-12.62, 6.31), (12.62, 6.31)])
inner = s3d.poly([(-10.62, -2.07), (-10.62, 4.31), (4.15, 4.31)])
part = s3d.extrude("SweptProfile", outer, PROFILE_HALF_HEIGHT * 2)
opening = s3d.extrude("opening", inner, PROFILE_HALF_HEIGHT * 2)
s3d.cut(part, opening)