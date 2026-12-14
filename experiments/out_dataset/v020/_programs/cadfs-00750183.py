import sand3d as s3d

HALF_WIDTH = 19.05
TOP_Y = 25.4
BOTTOM_Y = -25.4
EXTRUSION_OFFSET = 25.4
THICKNESS = 2.54
CHAMFER_WIDTH = 2.54

# These are the eight measured guide points defining the four sketch arcs, in perimeter order.
PROFILE_POINTS = [
    (0, TOP_Y),
    (-8.72, 20.68),
    (-18.44, 19.05),
    (-12.82, -4.77),
    (0, BOTTOM_Y),
    (12.82, -4.77),
    (18.44, 19.05),
    (8.72, 20.68),
]
profile = s3d.spline(PROFILE_POINTS, closed=True)
solid = s3d.extrude("Chamfered solid", profile, THICKNESS)
s3d.at(solid, z=0)
