import sand3d as s3d
PIPE_CENTER_RADIUS = 30.0
PIPE_THICKNESS = 6.0
ELBOW_ANGLE_DEG = 30.0
HOLE_DIAMETER = 6.0
CLEARANCE = 0.5
CHAMFER_DIST = 0.8
BOLT_DIAMETER = 4.0
BOLT_SPACING = 20.0

outer_radius = PIPE_CENTER_RADIUS + PIPE_THICKNESS / 2
inner_radius = PIPE_CENTER_RADIUS - PIPE_THICKNESS / 2
sector = s3d.poly([
    s3d.arc(center=(0, 0), r=outer_radius, start=-ELBOW_ANGLE_DEG, end=0),
    (inner_radius, 0),
    s3d.arc(center=(0, 0), r=inner_radius, start=0, end=-ELBOW_ANGLE_DEG),
    (outer_radius * 0.866, -outer_radius * 0.5),
])
elbow = s3d.extrude("elbow", sector, PIPE_THICKNESS)
s3d.transform(elbow, x=-PIPE_CENTER_RADIUS, y=PIPE_THICKNESS, z=outer_radius * 0.5, rx=90)
s3d.chamfer(elbow, CHAMFER_DIST, angle=30)
