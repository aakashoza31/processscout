import sand3d as s3d

HANDLE_LENGTH = 80
HANDLE_WIDTH = 30
HANDLE_HEIGHT = 20
BOSS_DIAMETER = 15
BOSS_HEIGHT = 10
CHAMFER_DISTANCE = 2
GRIP_NOTCH_WIDTH = 10
GRIP_NOTCH_DEPTH = 6
SIDE_RIB_WIDTH = 5
RIB_HEIGHT = 12
RIB_THICKNESS = 2
HOLE_DIAMETER = 5
HOLE_OFFSET_FROM_END = 15

body = s3d.box("handle", HANDLE_WIDTH, HANDLE_LENGTH, HANDLE_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HANDLE_HEIGHT)
s3d.chamfer(boss, CHAMFER_DISTANCE, angle=45)
s3d.join(body, boss)
notch = s3d.at(s3d.box("notch", HANDLE_HEIGHT / 2 + CHAMFER_DISTANCE, GRIP_NOTCH_WIDTH, GRIP_NOTCH_DEPTH), x=HANDLE_WIDTH / 2 - HANDLE_HEIGHT / 4, z=HANDLE_HEIGHT / 2)
s3d.cut(body, notch, s3d.transform(s3d.copy(notch), mirror="x"))
rib = s3d.at(s3d.box("rib", SIDE_RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=HANDLE_WIDTH / 2 + SIDE_RIB_WIDTH / 2, z=HANDLE_HEIGHT / 2)
s3d.join(body, rib, s3d.transform(s3d.copy(rib), mirror="x"))
s3d.hole(body, HOLE_DIAMETER, on=[(0, HANDLE_LENGTH / 2 - HOLE_OFFSET_FROM_END), (0, -(HANDLE_LENGTH / 2 - HOLE_OFFSET_FROM_END))])