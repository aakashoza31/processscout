import sand3d as s3d
A_LENGTH = 60.0
B_WIDTH = 40.0
C_THICKNESS = 4.0
CORNER_CUT = 15.0
HOLE_DIA = 8.0
HOLE_PITCH = 20.0
HOLE_EDGE = 10.0
CHAMFER = 2.0
RIB_H = 2.0
RIB_W = 5.0
GUSSET_H = 2.0
base_profile = s3d.poly([(-A_LENGTH / 2, -B_WIDTH / 2 + CORNER_CUT), (-A_LENGTH / 2, B_WIDTH / 2), (A_LENGTH / 2, B_WIDTH / 2), (A_LENGTH / 2, -B_WIDTH / 2), (-A_LENGTH / 2 + CORNER_CUT, -B_WIDTH / 2), (-A_LENGTH / 2 + CORNER_CUT, -B_WIDTH / 2 + CORNER_CUT)], chamfer=CHAMFER)
plate = s3d.extrude("plate", base_profile, C_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(A_LENGTH - 2 * CORNER_CUT, RIB_W), RIB_H), y=B_WIDTH / 2 - RIB_W / 2, z=C_THICKNESS)
gusset = s3d.at(s3d.extrude("gusset", s3d.poly([(0, 0), (0, -RIB_W), (-RIB_W, 0)]), GUSSET_H), x=A_LENGTH / 2 - CORNER_CUT, y=B_WIDTH / 2 - CORNER_CUT, z=C_THICKNESS)
s3d.join(plate, rib, gusset)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, HOLE_PITCH, HOLE_PITCH).move(y=HOLE_PITCH / 2))