import sand3d as s3d

DEPTH = 25.4

# Centred sketch outline, translated from the source's millimetre coordinates.
profile = s3d.poly([
    (-59.07, 55.93),
    (66.93, 0.46),
    (42.10, -55.93),
    (-66.93, -7.93),
    (-66.93, 42.39),
    (-42.11, -0.61),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH)