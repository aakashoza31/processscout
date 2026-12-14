import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 30.0
THICKNESS = 5.0
CENTRAL_HOLE_DIA = 6.5
CENTRAL_HOLE_TAP_DIA = 8.0
CHAMFER_SIZE = 1.5
KNURL_PITCH = 8.0
KNURL_WIDTH = 4.0
KNURL_DEPTH = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0

profile = s3d.poly([(-LEG_LENGTH / 2, -LEG_LENGTH / 2), (LEG_LENGTH / 2, -LEG_LENGTH / 2), (LEG_LENGTH / 2, -LEG_LENGTH / 2 + LEG_WIDTH), (-LEG_LENGTH / 2 + LEG_WIDTH, -LEG_LENGTH / 2 + LEG_WIDTH), (-LEG_LENGTH / 2 + LEG_WIDTH, LEG_LENGTH / 2), (-LEG_LENGTH / 2, LEG_LENGTH / 2)], chamfer=CHAMFER_SIZE)
part = s3d.extrude("L_bracket", profile, THICKNESS)
s3d.hole(part, CENTRAL_HOLE_DIA, on=(-20.0, -20.0))
s3d.hole(part, MOUNT_HOLE_DIA, on=[(-25.0, -25.0), (25.0, -25.0), (-25.0, 25.0), (-5.0, -5.0)])
s3d.pocket(part, s3d.rect(KNURL_WIDTH, KNURL_WIDTH), depth=KNURL_DEPTH, on=[s3d.Frame((-25.0, -25.0, THICKNESS)), s3d.Frame((-25.0, -17.0, THICKNESS)), s3d.Frame((-17.0, -25.0, THICKNESS)), s3d.Frame((-17.0, -17.0, THICKNESS)), s3d.Frame((-9.0, -25.0, THICKNESS)), s3d.Frame((-9.0, -17.0, THICKNESS)), s3d.Frame((-1.0, -25.0, THICKNESS)), s3d.Frame((-1.0, -17.0, THICKNESS)), s3d.Frame((7.0, -25.0, THICKNESS)), s3d.Frame((7.0, -17.0, THICKNESS)), s3d.Frame((15.0, -25.0, THICKNESS)), s3d.Frame((15.0, -17.0, THICKNESS)), s3d.Frame((23.0, -25.0, THICKNESS)), s3d.Frame((23.0, -17.0, THICKNESS))])