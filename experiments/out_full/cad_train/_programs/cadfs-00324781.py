import sand3d as s3d

OUTER_DIAMETER = 14.3002
BODY_LENGTH = 11.1252
THROUGH_HOLE_DIAMETER = 4.318
COUNTERBORE_DIAMETER = 9.525
COUNTERBORE_DEPTH = 6.35
EDGE_FILLET_RADIUS = 1.524

outer_radius = OUTER_DIAMETER / 2
through_hole_radius = THROUGH_HOLE_DIAMETER / 2
counterbore_radius = COUNTERBORE_DIAMETER / 2
fillet_center_radius = outer_radius - EDGE_FILLET_RADIUS

profile = s3d.poly([
    (through_hole_radius, 0),
    (through_hole_radius, BODY_LENGTH - COUNTERBORE_DEPTH),
    (counterbore_radius, BODY_LENGTH - COUNTERBORE_DEPTH),
    (counterbore_radius, BODY_LENGTH),
    (outer_radius, BODY_LENGTH),
    (outer_radius, EDGE_FILLET_RADIUS),
    s3d.arc(center=(fillet_center_radius, EDGE_FILLET_RADIUS), r=EDGE_FILLET_RADIUS, start=0, end=-90),
])
body = s3d.revolve("ParametricCounterboredBody", profile)