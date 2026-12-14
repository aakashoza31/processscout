import sand3d as s3d

HANDLE_LENGTH = 90.0
W = 20.0
H = 30.0
W2 = 25.0
H2 = 28.0
CR = 5.0
CIRCLE_RADIUS_TOP = CR / 2
CHAMFER_DISTANCE = 1.0

part = s3d.loft("lofted_handle", s3d.at(s3d.rect(W, H), z=0), s3d.at(s3d.rect(W2, H2), z=HANDLE_LENGTH))
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)