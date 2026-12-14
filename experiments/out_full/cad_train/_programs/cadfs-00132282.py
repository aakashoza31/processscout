import sand3d as s3d

EXTRUSION_DEPTH = 25.4

# Bounding-box-centred XY coordinates of the triangle vertices, rounded to 0.01 mm.
TRIANGLE_POINTS = [(-27.95, 27.54), (27.95, 14.21), (-11.54, -27.54)]
triangle = s3d.poly(TRIANGLE_POINTS)
prism = s3d.extrude("TriangularExtrusion", triangle, EXTRUSION_DEPTH)
