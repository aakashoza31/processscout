import sand3d as s3d
import math

BASE_RADIUS = 43
BASE_DEPTH = 8
FIN_HEIGHT = 60
FIN_RADIUS = 1.5
OUTER_FIN_RADIUS = 2
OVERLAP = 0.01
AXIAL_POSITIONS = (0, 6, 21, 38.41)
CYLINDER_VERTICES = 32

solid = s3d.cylinder("FinnedBase", 2 * BASE_RADIUS, BASE_DEPTH)
fin_height = FIN_HEIGHT + OVERLAP
fin_bottom = BASE_DEPTH - OVERLAP
fins = [
    s3d.at(s3d.cylinder("fin_0", 2 * FIN_RADIUS, fin_height), x=AXIAL_POSITIONS[0], z=fin_bottom),
    s3d.at(s3d.cylinder("fin_1", 2 * FIN_RADIUS, fin_height), x=AXIAL_POSITIONS[1], z=fin_bottom),
    s3d.at(s3d.cylinder("fin_2", 2 * FIN_RADIUS, fin_height), x=AXIAL_POSITIONS[2], z=fin_bottom),
    s3d.at(s3d.cylinder("fin_3", 2 * OUTER_FIN_RADIUS, fin_height), x=AXIAL_POSITIONS[3], z=fin_bottom),
]
fins += s3d.at(s3d.cylinder("ring_fin_6", 2 * FIN_RADIUS, fin_height), z=fin_bottom, on=s3d.ring(6, 6, start=360 / 7))
fins += s3d.at(s3d.cylinder("ring_fin_21", 2 * FIN_RADIUS, fin_height), z=fin_bottom, on=s3d.ring(17, 21))
fins += s3d.at(s3d.cylinder("ring_fin_30", 2 * FIN_RADIUS, fin_height), z=fin_bottom, on=s3d.ring(28, 30))
fins += s3d.at(s3d.cylinder("ring_fin_38", 2 * OUTER_FIN_RADIUS, fin_height), z=fin_bottom, on=s3d.ring(37, 38.41))
s3d.join(solid, fins)