import sand3d as s3d

LEFT_X = -1010.85
FAR_X = -1645.64
UPPER_LEFT_X = -1355.725
FAR_Y = 959.05
TOP_Y = 1150.9375
EXTRUSION_DEPTH = 11.8872

# Original outline translated by half the profile bounding-box width and height; coordinates rounded to 0.01 mm.
profile = s3d.poly([
    (822.82, -575.47),
    (-188.04, -575.47),
    (-822.82, 383.58),
    (-532.91, 575.47),
    (822.82, 575.47),
])
s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)