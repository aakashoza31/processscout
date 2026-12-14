import sand3d as s3d

RADIUS = 18.82
LENGTH = 127.0
FILLET_RADIUS = 12.7
END_FACE_RADIUS = RADIUS - FILLET_RADIUS

profile = s3d.poly([(0, 0), (END_FACE_RADIUS, 0), s3d.tangent_arc((RADIUS, FILLET_RADIUS)), (RADIUS, LENGTH), (0, LENGTH)])
part = s3d.revolve("FilletedCylinder", profile)