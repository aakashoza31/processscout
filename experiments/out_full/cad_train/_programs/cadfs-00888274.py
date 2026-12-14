import sand3d as s3d

EXTRUSION_DEPTH = 86.2

# Centred XY coordinates of the seven vertices of the translated sketch outline, in millimetres.
CENTERED_OUTLINE = [
    (37.31, -76.51),
    (-45.67, 86.37),
    (-6.94, 90.51),
    (38.77, 12.33),
    (45.67, -90.51),
    (38.36, -82.70),
    (5.28, -53.71),
]
profile = s3d.poly(CENTERED_OUTLINE)
s3d.extrude("Extruded sketch", profile, EXTRUSION_DEPTH)