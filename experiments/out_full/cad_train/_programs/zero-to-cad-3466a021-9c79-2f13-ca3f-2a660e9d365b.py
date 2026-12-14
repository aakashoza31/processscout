import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 6.0
SHOULDER_LENGTH = 30.0
SHOULDER_HEIGHT = 12.0
RIB_WIDTH = 5.0
RIB_SPACING = 4.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 6.0
SOCKET_DIAMETER = 4.0
SOCKET_DEPTH = 4.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 3.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))
shoulder = s3d.at(s3d.box("Shoulder", SHOULDER_LENGTH, BASE_WIDTH, SHOULDER_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, shoulder)
rib_count = int((SHOULDER_LENGTH - RIB_WIDTH) // (RIB_WIDTH + RIB_SPACING)) + 1
rib_frames = s3d.grid(rib_count, 1, RIB_WIDTH + RIB_SPACING).move(x=-SHOULDER_LENGTH / 2 + RIB_WIDTH / 2 + (rib_count - 1) * (RIB_WIDTH + RIB_SPACING) / 2)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BASE_WIDTH * 0.6, RIB_HEIGHT), z=BASE_THICKNESS + SHOULDER_HEIGHT, on=rib_frames)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER)