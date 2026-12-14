import sand3d as s3d

THICKNESS = 21.4
HOLE_DEPTH = 34.7
HOLE_DIAMETER = 15.86

# Measured Y/Z sketch coordinates in millimetres; rounded to 0.01 mm.
UPPER_EDGE_CONTROL_POINTS = [(-52.96, 20.32), (35.45, 25.98), (120.71, 31.01), (152.80, 44.23), (196.22, 52.72), (241.52, 46.75)]
profile = s3d.poly([s3d.spline(UPPER_EDGE_CONTROL_POINTS), (241.52, 10.43), (-58.45, 10.43), (-52.96, 20.32)])
plane = s3d.Frame((-10.70, -91.54, -10.43), normal=(1,0,0), up=(0,0,1))
body = s3d.extrude("Profile", profile, THICKNESS, on=plane)
hole_frame = s3d.Frame((10.66, 149.99, 18.35), normal=(0,-1,0), up=(0,0,1))
s3d.hole(body, HOLE_DIAMETER, on=hole_frame, depth=HOLE_DEPTH)