import sand3d as s3d

LEG_LENGTH = 100.0
LEG_WIDTH = 30.0
LEG_THICKNESS = 8.0
EXTRUSION_LEN = 20.0
OUTER_CHAMFER = 2.0
HOLE_DIA = 4.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0

part = s3d.extrude("L_angle", s3d.poly([
    (0, 0),
    (LEG_WIDTH - OUTER_CHAMFER, 0),
    (LEG_WIDTH, OUTER_CHAMFER),
    (LEG_WIDTH, LEG_THICKNESS - OUTER_CHAMFER),
    (LEG_WIDTH - OUTER_CHAMFER, LEG_THICKNESS),
    (LEG_THICKNESS, LEG_THICKNESS),
    (LEG_THICKNESS, LEG_LENGTH),
    (0, LEG_LENGTH),
]), EXTRUSION_LEN)
s3d.transform(part, x=-LEG_WIDTH / 2, y=-LEG_LENGTH / 2)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_DEPTH,
           on=s3d.Frame((LEG_THICKNESS / 2 - LEG_WIDTH / 2, LEG_LENGTH / 2, EXTRUSION_LEN / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(part, HOLE_DIA, depth=LEG_WIDTH + LEG_THICKNESS,
         on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING,
                     on=s3d.Frame((LEG_WIDTH / 2 - LEG_WIDTH / 2, 0, EXTRUSION_LEN / 2), normal=(1, 0, 0), up=(0, 0, 1))))