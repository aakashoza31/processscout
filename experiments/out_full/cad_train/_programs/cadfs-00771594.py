import sand3d as s3d

EXTRUSION_DEPTH = 25.4
EXTRUSION_OFFSET = 25.4
CIRCLE_RADIUS = 29.57

# Outline vertices translated by the centre of the polygon-and-circle union bounding box; coordinates are rounded to 0.01 mm.
PROFILE_POINTS = [(42.89, 18.66), (42.89, -18.66), (13.70, -41.93), (-22.68, -33.63), (-38.88, 0.00), (-22.68, 33.63), (13.70, 41.93)]

profile = s3d.extrude("Profile", s3d.poly(PROFILE_POINTS), EXTRUSION_DEPTH)
circle = s3d.at(s3d.cylinder("Circle", CIRCLE_RADIUS * 2, EXTRUSION_DEPTH), x=-13.31, y=4.06)
s3d.join(profile, circle)