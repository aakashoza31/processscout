import sand3d as s3d

HALF_LEN = 40
HALF_WID = 30
NOTCH_WIDTH = 15
NOTCH_DEPTH = 5
THICKNESS = 8

profile = s3d.poly([(-HALF_LEN, -HALF_WID), (HALF_LEN, -HALF_WID), (HALF_LEN, -NOTCH_DEPTH), (HALF_LEN - NOTCH_WIDTH, -NOTCH_DEPTH), (HALF_LEN - NOTCH_WIDTH, HALF_WID), (-HALF_LEN, HALF_WID)])
plate = s3d.extrude("Profile", profile, THICKNESS)
s3d.at(plate, x=-NOTCH_WIDTH / 2)