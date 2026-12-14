import sand3d as s3d

SIDE = 101.6
HALF_SIDE = SIDE / 2
RADIUS_1 = 44.45
RADIUS_2 = 31.75
RADIUS_3 = 22.225
RADIUS_4 = 14.2875
DEPTH_1 = 12.7
DEPTH_2 = 9.525
DEPTH_3 = 7.9375
DEPTH_4 = 7.3152

part = s3d.box("Stepped-bore cube", SIDE, SIDE, SIDE)

def bore_face(face):
    s3d.hole(part, 2 * RADIUS_1, depth=DEPTH_1, on=face)
    s3d.hole(part, 2 * RADIUS_2, depth=DEPTH_2, on=face.offset(-DEPTH_1))
    s3d.hole(part, 2 * RADIUS_3, depth=DEPTH_3, on=face.offset(-(DEPTH_1 + DEPTH_2)))
    s3d.hole(part, 2 * RADIUS_4, depth=DEPTH_4, on=face.offset(-(DEPTH_1 + DEPTH_2 + DEPTH_3)))

bore_face(s3d.Frame((HALF_SIDE, 0, HALF_SIDE), normal=(1, 0, 0)))
bore_face(s3d.Frame((-HALF_SIDE, 0, HALF_SIDE), normal=(-1, 0, 0)))
bore_face(s3d.Frame((0, HALF_SIDE, HALF_SIDE), normal=(0, 1, 0)))
bore_face(s3d.Frame((0, -HALF_SIDE, HALF_SIDE), normal=(0, -1, 0)))
bore_face(s3d.Frame((0, 0, SIDE), normal=(0, 0, 1)))
bore_face(s3d.Frame((0, 0, 0), normal=(0, 0, -1)))