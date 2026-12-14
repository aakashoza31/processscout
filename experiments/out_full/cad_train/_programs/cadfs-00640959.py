import sand3d as s3d

OUTER_RADIUS = 114.3
EXTRUDE_DEPTH = 406.4
START_OFFSET = 25.4
FILLET_RADIUS = 50.8

profile = s3d.poly([
    (0, 0),
    (OUTER_RADIUS - FILLET_RADIUS, 0),
    s3d.tangent_arc((OUTER_RADIUS, FILLET_RADIUS)),
    (OUTER_RADIUS, EXTRUDE_DEPTH - FILLET_RADIUS),
    s3d.tangent_arc((OUTER_RADIUS - FILLET_RADIUS, EXTRUDE_DEPTH)),
    (0, EXTRUDE_DEPTH),
])
part = s3d.revolve("FilletedExtrusion", profile)