import sand3d as s3d
import math
BASE_LENGTH = 140.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 10.0
BASE_CORNER_RADIUS = 20.0
FIN_THICKNESS = 10.0
FIN_BOTTOM_Z = 5.0
FIN_CENTER_Z = 55.0
FIN_ARC_RADIUS = 20.0
FIN_HOLE_RADIUS = 12.5
FIN_HOLE_Z = 55.0
MOUNT_HOLE_DIAMETER = 20.0
HALF_LENGTH = BASE_LENGTH / 2
HALF_WIDTH = BASE_WIDTH / 2
ENDPOINT_Z = 68.13
ENDPOINT_X = math.sqrt(FIN_ARC_RADIUS ** 2 - (ENDPOINT_Z - FIN_CENTER_Z) ** 2)
ARC_ANGLE = math.degrees(math.atan2(ENDPOINT_Z - FIN_CENTER_Z, ENDPOINT_X))
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
fin_profile = s3d.poly([(-HALF_LENGTH, FIN_BOTTOM_Z), (HALF_LENGTH, FIN_BOTTOM_Z), (ENDPOINT_X, ENDPOINT_Z), s3d.arc(center=(0, FIN_CENTER_Z), r=FIN_ARC_RADIUS, start=ARC_ANGLE, end=180-ARC_ANGLE), (-ENDPOINT_X, ENDPOINT_Z)])
fin = s3d.extrude("fin", fin_profile, FIN_THICKNESS, on=s3d.Frame((0, -FIN_THICKNESS / 2, 0), normal=(0, 1, 0)))
s3d.join(base, fin)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 102.5, 40).move(y=0))
s3d.hole(base, FIN_HOLE_RADIUS * 2, on=s3d.Frame((0, 0, FIN_HOLE_Z), normal=(0, 1, 0)))