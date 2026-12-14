import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
LEG_THICKNESS = 6.0
BEVEL_DISTANCE = 2.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 4.0
HOLE_DIA = 5.0
HOLE_OFFSET_FROM_END = 15.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0

part = s3d.extrude("L_angle", s3d.poly([
    (-LEG_WIDTH / 2, -LEG_WIDTH / 2),
    (LEG_WIDTH / 2, -LEG_WIDTH / 2),
    (LEG_WIDTH / 2, -LEG_WIDTH / 2 + LEG_THICKNESS),
    (-LEG_WIDTH / 2 + LEG_THICKNESS, -LEG_WIDTH / 2 + LEG_THICKNESS),
    (-LEG_WIDTH / 2 + LEG_THICKNESS, LEG_WIDTH / 2),
    (-LEG_WIDTH / 2, LEG_WIDTH / 2)
], chamfer=BEVEL_DISTANCE), LEG_LENGTH)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=[
    s3d.Frame((0, -LEG_WIDTH / 2 + LEG_THICKNESS / 2, LEG_LENGTH)),
    s3d.Frame((-LEG_WIDTH / 2 + LEG_THICKNESS / 2, 0, LEG_LENGTH)),
    s3d.Frame((0, -LEG_WIDTH / 2 + LEG_THICKNESS / 2, 0), normal=(0, 0, -1)),
    s3d.Frame((-LEG_WIDTH / 2 + LEG_THICKNESS / 2, 0, 0), normal=(0, 0, -1)),
])
s3d.hole(part, HOLE_DIA, depth=LEG_LENGTH + LEG_THICKNESS, on=[
    s3d.Frame((LEG_WIDTH / 2 - HOLE_OFFSET_FROM_END, 0, LEG_LENGTH)),
    s3d.Frame((0, LEG_WIDTH / 2 - HOLE_OFFSET_FROM_END, LEG_LENGTH)),
])