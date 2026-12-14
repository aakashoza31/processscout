import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 1.0
INSERT_DIAMETER = 6.0
INSERT_LENGTH = 10.0

outer = s3d.extrude("Chute", s3d.poly([
    (-19, -15), (19, -15),
    s3d.tangent_arc((20, -14)),
    (20, -5),
    s3d.arc(center=(0, -5), r=20, start=0, end=180),
    (-20, -14),
    s3d.tangent_arc((-19, -15)),
]), CHUTE_LENGTH)
inner = s3d.at(s3d.extrude("Cavity", s3d.poly([
    (-17, -13), (17, -13),
    s3d.tangent_arc((18, -12)),
    (18, -5),
    s3d.arc(center=(0, -5), r=18, start=0, end=180),
    (-18, -12),
    s3d.tangent_arc((-17, -13)),
]), CHUTE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, INSERT_DIAMETER, on=s3d.Frame((-CHUTE_WIDTH / 2, -10, CHUTE_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)), depth=INSERT_LENGTH + WALL_THICKNESS)