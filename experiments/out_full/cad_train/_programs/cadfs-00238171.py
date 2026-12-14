import sand3d as s3d

HANDLE_RADIUS = 3.0
HANDLE_LENGTH_POSITIVE = 25.4
HANDLE_LENGTH_NEGATIVE = 12.2
HANDLE_LENGTH = HANDLE_LENGTH_POSITIVE + HANDLE_LENGTH_NEGATIVE
EYE_OUTER_RADIUS = 12.69
EYE_INNER_RADIUS = 8.46
EYE_HEIGHT = 17.78
EDGE_FILLET = 5.08

EYE_OFFSET = (HANDLE_LENGTH - EYE_OUTER_RADIUS * 2) / 2

eye = s3d.tube("EyeRing", EYE_OUTER_RADIUS * 2, EYE_INNER_RADIUS * 2, EYE_HEIGHT)
eye = s3d.at(eye, x=EYE_OFFSET)
s3d.fillet(eye, EDGE_FILLET, edges="all")
handle = s3d.extrude("Handle", s3d.polygon(6, HANDLE_RADIUS * 2), HANDLE_LENGTH)
handle = s3d.at(handle, x=EYE_OFFSET, y=0, z=EYE_HEIGHT / 2, ry=-90)
s3d.fillet(handle, HANDLE_RADIUS * 0.28, edges="all")
s3d.join(eye, handle)