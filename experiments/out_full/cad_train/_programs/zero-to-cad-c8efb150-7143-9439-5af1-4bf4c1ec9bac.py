import sand3d as s3d

BODY_LENGTH = 80
BODY_WIDTH = 60
BODY_HEIGHT = 20
RIB_WIDTH = 5
RIB_LENGTH = 10
RIB_HEIGHT = 8
RIB_GAP = 2
PIN_HOLE_DIA = 6
CHAMFER_SIZE = 1
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_OFFSET = 20
POCKET_WIDTH = 30
POCKET_LENGTH = 25
POCKET_DEPTH = 5

body = s3d.extrude("body", s3d.rect(BODY_LENGTH, BODY_WIDTH, chamfer=CHAMFER_SIZE), BODY_HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=[s3d.Frame((BODY_LENGTH / 2 + RIB_GAP, 0, BODY_HEIGHT)), s3d.Frame((-(BODY_LENGTH / 2 + RIB_GAP), 0, BODY_HEIGHT)), s3d.Frame((0, BODY_WIDTH / 2 + RIB_GAP, BODY_HEIGHT)), s3d.Frame((0, -(BODY_WIDTH / 2 + RIB_GAP), BODY_HEIGHT))])
s3d.join(body, ribs)
s3d.hole(body, PIN_HOLE_DIA)
side_frames = [s3d.Frame((-MOUNT_HOLE_OFFSET, BODY_WIDTH / 2, 0), normal=(0, -1, 0)), s3d.Frame((MOUNT_HOLE_OFFSET, BODY_WIDTH / 2, 0), normal=(0, -1, 0))]
s3d.hole(body, MOUNT_HOLE_DIA, depth=BODY_WIDTH + BODY_HEIGHT, on=side_frames)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH + RIB_HEIGHT / 2, on=body.face("top"))