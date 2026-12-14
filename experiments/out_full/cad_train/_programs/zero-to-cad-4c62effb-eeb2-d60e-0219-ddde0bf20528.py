import sand3d as s3d
R1 = 5
R2 = 10
R3 = 15
H1 = 20
H2 = 20
FILLET_R = 1
HOLE_D = 4
TOTAL_HEIGHT = H1 + H2
body = s3d.loft("Bellows", s3d.at(s3d.circle(R1 * 2), z=0), s3d.at(s3d.circle(R2 * 2), z=H1), s3d.at(s3d.circle(R3 * 2), z=TOTAL_HEIGHT))
s3d.fillet(body, FILLET_R, edges="start end")
s3d.hole(body, HOLE_D)