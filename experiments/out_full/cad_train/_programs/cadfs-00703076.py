import sand3d as s3d

EXTRUSION_DEPTH = 270
SHELL_THICKNESS = 7

# These are the nine measured vertices of the cup's faceted plan outline.
outline = s3d.poly([
    (87.60, -23.99),
    (51.68, -74.69),
    (-8.42, -90.44),
    (-64.58, -63.87),
    (-90.53, -7.41),
    (-74.11, 52.51),
    (-23.02, 87.86),
    (38.84, 82.10),
    (82.53, 37.93),
])
cup = s3d.extrude("Cup", outline, EXTRUSION_DEPTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.offset(outline, -SHELL_THICKNESS), EXTRUSION_DEPTH - SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(cup, cavity)
s3d.at(cup, x=1.46, y=1.29)
