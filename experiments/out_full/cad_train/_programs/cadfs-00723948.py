import sand3d as s3d

EXTRUSION_OFFSET = 25.4
WALL_HEIGHT = 40.64
WALL_THICKNESS = 2.54

# Centred source-footprint vertices (millimetres), rounded to 0.01.
FOOTPRINT_POINTS = [
    (27.75, 53.52),
    (57.46, 18.22),
    (53.52, -27.75),
    (18.23, -57.46),
    (-27.75, -53.52),
    (-57.46, -18.23),
    (-53.52, 27.75),
    (-18.23, 57.46),
]
footprint = s3d.offset(s3d.poly(FOOTPRINT_POINTS), WALL_THICKNESS)
shell = s3d.extrude("OctagonalShell", footprint, WALL_HEIGHT)
s3d.shell(shell, WALL_THICKNESS, open="top")