import sand3d as s3d

CONSTRUCTION_CIRCLE_RADIUS = 51.62
EXTRUSION_DEPTH = 25.4

# Recentered sketch outline vertices, rounded to 0.01 mm.
OUTLINE = [(-55.77, -18.05), (-47.50, 30.98), (-4.01, 55.08), (41.95, 36.11), (55.77, -11.65), (27.05, -52.24), (-22.59, -55.08)]
solid = s3d.extrude("extruded_polygon", s3d.poly(OUTLINE), EXTRUSION_DEPTH)
