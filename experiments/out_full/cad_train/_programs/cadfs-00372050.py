import sand3d as s3d

THICKNESS = 12.7
WIDTH = 508
HALF = WIDTH / 2

outline = s3d.poly([
    (-HALF, -HALF), (-155, -HALF), (-155, 40),
    (-150, 95), (-120, 140), (-70, 160), (0, 165),
    (70, 160), (120, 140), (150, 95), (155, 40),
    (155, -HALF), (HALF, -HALF), (HALF, HALF),
    (-HALF, HALF), (-HALF, 115), (-242, 115),
    (-242, 100), (-HALF, 100)
], fillet=4)
plate = s3d.extrude("plate", outline, THICKNESS)
s3d.transform(plate, ry=90)