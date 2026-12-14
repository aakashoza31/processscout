import sand3d as s3d

W = 30
H = 10
NOTCH_X = 5
NOTCH_DEPTH = 3
THICKNESS = 1

profile = s3d.poly([(-W / 2, -H / 2), (W / 2, -H / 2), (W / 2, H / 2), (NOTCH_X, H / 2), (NOTCH_X, H / 2 - NOTCH_DEPTH)])
part = s3d.extrude("Profile", profile, THICKNESS)