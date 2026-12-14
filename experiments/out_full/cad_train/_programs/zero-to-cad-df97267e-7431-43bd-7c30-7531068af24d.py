import sand3d as s3d

INNER_RADIUS = 20.0
OUTER_RADIUS = 30.0
THICKNESS = 8.0
RIM_AMPLITUDE = 5.0
CENTRAL_HOLE_DIAMETER = 6.0
BOLT_HOLE_DIAMETER = 3.0
BOLT_PATTERN_COUNT = 6
BOLT_PATTERN_RADIUS = 34.0
CHAMFER_SIZE = 0.5

# Rounded sampled points on the source's interpolated rim, shifted by the outline's bounding-box centre.
RIM_CONTROL_POINTS = [
    (23.86, 28.25),
    (0.15, 29.54),
    (-23.57, 28.25),
    (-29.85, 4.54),
    (-18.57, -14.18),
    (0.15, -30.47),
    (18.86, -14.18),
]
profile = s3d.poly([
    (30.15, 4.54),
    s3d.spline(RIM_CONTROL_POINTS),
])
hub = s3d.extrude("HubPart", profile, THICKNESS)
s3d.hole(hub, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(hub, CHAMFER_SIZE, angle=20.0, edges="side")