import sand3d as s3d
import math

BASE_RADIUS = 30.0
BASE_HEIGHT = 5.0
FIN_COUNT = 12
FIN_THICKNESS = 2.0
FIN_HEIGHT = 20.0
FIN_BASE_WIDTH = 4.0
ARC_RADIUS = 3.0
FILLET_RADIUS = 0.5
OVERLAP = 0.5

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_HEIGHT)
profile = s3d.poly([(0, 0), (0, FIN_BASE_WIDTH), (0, FIN_BASE_WIDTH + FIN_HEIGHT - ARC_RADIUS), s3d.arc(center=(1.5, 22.5), r=2.12, start=225, end=45), (FIN_BASE_WIDTH, 0)])
fin = s3d.extrude("Fin", profile, FIN_THICKNESS)
fin = s3d.at(fin, rx=90, rz=90)
fins = s3d.at(s3d.copy(fin), on=s3d.ring(FIN_COUNT, BASE_RADIUS - OVERLAP))
s3d.join(base, fins)