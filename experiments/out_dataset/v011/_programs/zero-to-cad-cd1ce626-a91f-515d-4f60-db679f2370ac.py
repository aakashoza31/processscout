import sand3d as s3d

CAP_OUTER_RADIUS = 45.0
WALL_THICKNESS = 5.0
CAP_HEIGHT = 20.0
TOP_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 8
HOLE_CIRCLE_RADIUS = 30.0
ARC_OFFSET = 5.0

inner_radius = CAP_OUTER_RADIUS - WALL_THICKNESS
profile = s3d.poly([
    (inner_radius, 0),
    (CAP_OUTER_RADIUS, 0),
    s3d.spline([
        (CAP_OUTER_RADIUS, 0),
        (CAP_OUTER_RADIUS + ARC_OFFSET * 0.7071, 2.929),
        (CAP_OUTER_RADIUS + ARC_OFFSET, CAP_HEIGHT / 2),
        (CAP_OUTER_RADIUS + ARC_OFFSET * 0.7071, 17.071),
        (CAP_OUTER_RADIUS, CAP_HEIGHT),
    ], tangents=((1, 0), (-1, 0))),
    (inner_radius + TOP_FILLET_RADIUS, CAP_HEIGHT),
    (inner_radius, CAP_HEIGHT),
])
cap = s3d.revolve("Cap", profile)
