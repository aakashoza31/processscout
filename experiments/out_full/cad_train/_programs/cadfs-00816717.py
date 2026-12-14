import sand3d as s3d

THICKNESS = 7.0
HOLE_RADIUS = 11.0
LOBE_HOLE_OFFSET = 27.67
VERTICAL_HOLE_OFFSET = 26.67
CENTER_TIP = 14.38
CENTER_DIAG = 10.17
OUTER_X = 40.36
OUTER_Y = 10.98
OUTER_ARC_X = 30.84
OUTER_ARC_Y = 16.47
INNER_X = 12.04
INNER_Y = 5.62
HOLE_END_X = 38.67
HOLE_END_Y = 8.05
HOLE_SHOULDER_X = 29.15
HOLE_SHOULDER_Y = 13.55
CORNER_RADIUS = 6.35

hub = s3d.extrude("hub", s3d.polygon(8, 2 * CENTER_TIP), THICKNESS)
# The following explicit coordinates are the sketch's lobe-profile control points and arc centres.
lobe_profile = s3d.poly([
    (-OUTER_X, OUTER_Y), (-OUTER_X, -OUTER_Y),
    s3d.arc(center=(-34.01, -10.98), r=CORNER_RADIUS, start=180, end=240),
    (-OUTER_ARC_X, -OUTER_ARC_Y), (-INNER_X, -INNER_Y),
    (-12.66, -4.03), (-HOLE_SHOULDER_X, -HOLE_SHOULDER_Y),
    s3d.arc(center=(-32.32, -8.05), r=CORNER_RADIUS, start=240, end=180),
    (-HOLE_END_X, -HOLE_END_Y), (-HOLE_END_X, HOLE_END_Y),
    s3d.arc(center=(-32.32, 8.05), r=CORNER_RADIUS, start=180, end=120),
    (-HOLE_SHOULDER_X, HOLE_SHOULDER_Y), (-12.66, 4.03),
    (-INNER_X, INNER_Y), (-OUTER_ARC_X, OUTER_ARC_Y),
    s3d.arc(center=(-34.01, 10.98), r=CORNER_RADIUS, start=120, end=180),
])
lobes = s3d.at(s3d.extrude("lobe", lobe_profile, THICKNESS), on=s3d.ring(4, 0))
part = s3d.join(hub, lobes)
s3d.hole(part, 2 * HOLE_RADIUS, on=[(0, 0), (-LOBE_HOLE_OFFSET, 0), (LOBE_HOLE_OFFSET, 0), (-0.12, -VERTICAL_HOLE_OFFSET), (-0.12, VERTICAL_HOLE_OFFSET)])