import sand3d as s3d

HEIGHT = 70
WIDTH = 70
EXTRUSION_DEPTH = 760
CORNER_RADIUS = 10

# Sketch outline points, shifted by half-width and half-height to centre its XY bounds.
PROFILE_POINTS = [
    (35, -35),
    (35, 35),
    (13.18, 35),
    s3d.arc(through=(10.07, 34.67), to=(7.09, 33.71)),
    (-26.09, 18.96),
    s3d.arc(through=(-32.58, 13.43), to=(-35, 5.25)),
    (-35, -35),
]
profile = s3d.offset(s3d.poly(PROFILE_POINTS), 1.36)
part = s3d.extrude("Extruded profile", profile, EXTRUSION_DEPTH)
s3d.chamfer(part, CORNER_RADIUS, edges="top bottom")