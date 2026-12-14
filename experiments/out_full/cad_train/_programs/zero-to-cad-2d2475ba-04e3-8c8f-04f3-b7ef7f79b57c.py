import sand3d as s3d

BODY_OUTER_DIA = 80.0
BODY_INNER_DIA = 40.0
BODY_LENGTH = 100.0
PORT_DIA = 20.0
PORT_OFFSET = 20.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = (BODY_OUTER_DIA - BODY_INNER_DIA) / 2.0 - 2.0
KEYWAY_FILLET = 5.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_SPACING = 30.0
FLANGE_THICK = 10.0
FLANGE_DIA = 120.0

body = s3d.tube("Body", BODY_OUTER_DIA, BODY_INNER_DIA, BODY_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_DIA, FLANGE_THICK), z=BODY_LENGTH)
s3d.join(body, flange)
s3d.hole(body, PORT_DIA, on=s3d.Frame((-BODY_OUTER_DIA / 2.0, 0, PORT_OFFSET), normal=(-1, 0, 0)), depth=BODY_OUTER_DIA / 2.0 + 1.0)
mount_frames = [s3d.Frame((-BODY_OUTER_DIA / 2.0, y, z), normal=(-1, 0, 0)) for y in (-MOUNT_SPACING / 2.0, MOUNT_SPACING / 2.0) for z in (BODY_LENGTH / 2.0 - MOUNT_SPACING / 2.0, BODY_LENGTH / 2.0 + MOUNT_SPACING / 2.0)]
s3d.hole(body, MOUNT_HOLE_DIA, on=mount_frames, depth=BODY_OUTER_DIA / 2.0 + 1.0)
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, BODY_LENGTH, KEYWAY_DEPTH), x=BODY_OUTER_DIA / 2.0 - KEYWAY_DEPTH, z=0)
s3d.cut(body, keyway)
s3d.chamfer(body, CHAMFER_SIZE, angle=30.0)
s3d.transform(body, z=0.1)