import sand3d as s3d

EXTRUSION_DEPTH = 25.4

# OUTLINE_COORDINATES are the seven measured vertices of the concave profile in order.
OUTLINE_COORDINATES = [
    (58.87, -69.34),
    (58.87, 6.86),
    (33.47, 6.86),
    (8.07, -31.24),
    (-17.33, 6.86),
    (-42.73, 6.86),
    (-42.73, -69.34),
]
profile = s3d.poly(OUTLINE_COORDINATES)
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, anchor="bottom")