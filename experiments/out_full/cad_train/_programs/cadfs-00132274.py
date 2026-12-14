import sand3d as s3d

DEPTH = 50.8

# Outline points from the source sketch, rounded to 0.01 mm.
outline_points = [(-27.10, 24.11), (-7.75, 35.43), (14.55, 33.22), (31.30, 18.32), (36.09, -3.57), (27.10, -24.11), (7.75, -35.43), (-14.55, -33.22), (-31.30, -18.32), (-36.09, 3.57)]
profile = s3d.poly(outline_points)
part = s3d.extrude("ExtrudedPolygon", profile, DEPTH)