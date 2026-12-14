import sand3d as s3d

EXTRUSION_OFFSET = 25.4
THICKNESS = 3.0
HOLE_RADIUS = 1.5
ARC_SEGMENTS = 12
CIRCLE_SEGMENTS = 32

# Sketch points in millimetres; the profile follows the straight sides and three rounded corners.
A = (-62.68, 73.75)
B = (49.55, -22.79)
C = (43.12, -56.83)
D = (-96.61, -105.75)
E = (-109.74, -94.45)
F = (-79.03, 68.03)
ARC_BC_MID = (56.16, -41.67)
ARC_DE_MID = (-106.43, -103.89)
ARC_FA_MID = (-72.51, 75.61)
HOLE_CENTERS = [(-103.17, -100.10), (-96.65, -92.52)]

profile = s3d.poly([A, B, s3d.arc(through=ARC_BC_MID, to=C), D, s3d.arc(through=ARC_DE_MID, to=E), F, s3d.arc(through=ARC_FA_MID, to=A)])
plate = s3d.extrude("Plate", profile, 2 * THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTERS)
s3d.at(plate, x=30.09, y=16, z=0)
