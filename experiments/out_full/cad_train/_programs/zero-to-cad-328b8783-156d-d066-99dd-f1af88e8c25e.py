import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 8
RIB_HEIGHT = 6
RIB_WIDTH = 6
RIB_SPACING = 12
RIB_START_OFFSET = 10
MOUNT_HOLE_DIA = 5
BLIND_HOLE_DIA = 4
BLIND_HOLE_DEPTH = 6
CHAMFER_SIZE = 1


def make_rib(x):
    rib = s3d.at(s3d.box("rib", RIB_WIDTH, BRACKET_WIDTH - 2 * RIB_START_OFFSET, RIB_HEIGHT), x=x, z=BRACKET_THICKNESS)
    return s3d.chamfer(rib, CHAMFER_SIZE, edges="top")

base = s3d.box("bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
rib_a = make_rib(-20)
rib_b = make_rib(-8)
rib_c = make_rib(4)
rib_d = make_rib(16)
rib_e = make_rib(28)
rib_f = make_rib(40)
s3d.join(base, rib_a, rib_b, rib_c, rib_d, rib_e, rib_f)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-BRACKET_LENGTH / 4, 0), (BRACKET_LENGTH / 4, 0)])
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, BLIND_HOLE_DEPTH)))