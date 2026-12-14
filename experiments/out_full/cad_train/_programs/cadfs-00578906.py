import sand3d as s3d

BASE_DEPTH = 25.4
RAISED_DEPTH = 12.7

# Footprint outline coordinates in millimetres, centred on its bounding box.
base = s3d.extrude("Base", s3d.poly([(-44.63, 56.20), (-18.78, 60.55), (47.63, 34.70), (47.63, -39.32), (15.78, -55.65), (-46.54, -26.81), (-47.63, 1.22), (-34.02, 8.30), (-34.02, 29.34), (-44.63, 34.70)]), BASE_DEPTH)
raised = s3d.extrude("Raised", s3d.poly([(-34.02, 29.34), (13.88, 5.03), (27.49, 10.48), (27.49, -21.09), (-34.02, 8.30)]), RAISED_DEPTH)
s3d.at(raised, z=BASE_DEPTH)