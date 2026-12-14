import sand3d as s3d

EXTRUSION_DEPTH = 25.4
FILLET_RADIUS = 5.08

# Origin-centred sketch control points for the two bowed sides and their end bridge.
OUTER_SIDE = [
    (40.75, -164.13),
    (36.39, 3.36),
    (-10.76, 164.13),
]
INNER_SIDE = [
    (6.82, -164.13),
    (13.34, 4.48),
    (-41.24, 164.13),
]
profile = s3d.poly([
    s3d.spline(OUTER_SIDE),
    (-41.24, 164.13),
    s3d.spline(list(reversed(INNER_SIDE))),
])
strip = s3d.extrude("CurvedStrip", profile, EXTRUSION_DEPTH)
s3d.fillet(strip, FILLET_RADIUS, edges="top bottom")