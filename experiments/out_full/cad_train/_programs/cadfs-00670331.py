import sand3d as s3d

EXTRUSION_DEPTH = 14.0
FILLET_RADIUS = 10.5
BEVEL_SEGMENTS = 8

# Seven measured vertices of the symmetric, flat-sided end profile, centred in its bounding box.
PROFILE_POINTS = [
    (-5.14, 11.25),
    (5.14, 11.25),
    (11.54, 3.22),
    (9.25, -6.79),
    (0.0, -11.25),
    (-9.25, -6.79),
    (-11.54, 3.22),
]
profile = s3d.poly(PROFILE_POINTS)
part = s3d.extrude("Filleted extrusion", profile, EXTRUSION_DEPTH * 2)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")