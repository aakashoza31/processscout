import sand3d as s3d

EXTRUSION_DEPTH = 60.0
EXTRUSION_OFFSET = 25.0
SHELL_THICKNESS = 1.5

# Rounded measured XY coordinates of the rounded six-sided sketch; arcs pass through each listed midpoint.
profile = s3d.poly([
    (4.34, 32.48),
    (22.69, 23.64),
    s3d.arc(through=(26.17, 20.87), to=(28.10, 16.86)),
    (32.63, -3.00),
    s3d.arc(through=(32.63, -7.45), to=(30.70, -11.46)),
    (18.00, -27.38),
    s3d.arc(through=(14.52, -30.16), to=(10.18, -31.15)),
    (-10.18, -31.15),
    s3d.arc(through=(-14.52, -30.16), to=(-18.00, -27.38)),
    (-30.70, -11.46),
    s3d.arc(through=(-32.63, -7.45), to=(-32.63, -3.00)),
    (-28.10, 16.86),
    s3d.arc(through=(-26.17, 20.87), to=(-22.69, 23.64)),
    (-4.34, 32.48),
    s3d.arc(through=(0.00, 33.47), to=(4.34, 32.48)),
])
body = s3d.extrude("Shelled extruded profile", profile, EXTRUSION_DEPTH)
body = s3d.shell(body, SHELL_THICKNESS)
body = s3d.scale(body, 1.033)
body = s3d.at(body, x=0, y=-1.18, z=0)