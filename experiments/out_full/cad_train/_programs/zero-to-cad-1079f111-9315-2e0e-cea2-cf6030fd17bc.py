import sand3d as s3d

OVERALL_LENGTH = 80.0
HANDLE_LENGTH = 60.0
GRIP_LENGTH = 20.0
BODY_WIDTH = 20.0
BODY_HEIGHT = 20.0
GRIP_DIAMETER = 30.0
WALL_THICKNESS = 3.0
MOUNT_HOLE_DIA = 8.0
COUNTERBORE_DIA = 12.0
COUNTERBORE_DEPTH = 4.0
MOUNT_HOLE_DEPTH = 10.0
RIB_WIDTH = 4.0
SIDE_POCKET_WIDTH = 6.0
SIDE_POCKET_DEPTH = 8.0
CHAMFER_SIZE = 1.0
OVERLAP = 1.0

body = s3d.at(s3d.box("body", HANDLE_LENGTH, BODY_WIDTH, BODY_HEIGHT), x=-9.5, z=5)
grip = s3d.at(s3d.cylinder("grip", GRIP_DIAMETER, GRIP_LENGTH), x=19.5, z=15, ry=90)
s3d.join(body, grip)
s3d.hole(body, COUNTERBORE_DIA, on=s3d.Frame((-40, 0, 15), normal=(1, 0, 0), up=(0, 0, 1)))
rib = s3d.at(s3d.box("rib", HANDLE_LENGTH, RIB_WIDTH, BODY_HEIGHT - 2 * WALL_THICKNESS), x=-9.5, z=5)
s3d.join(body, rib)
pockets = s3d.at(s3d.box("pockets", HANDLE_LENGTH - 10, SIDE_POCKET_WIDTH, SIDE_POCKET_DEPTH), x=-9.5, z=11)
s3d.cut(body, s3d.at(pockets, y=BODY_WIDTH / 2 - SIDE_POCKET_WIDTH / 2), s3d.at(s3d.copy(pockets), y=-(BODY_WIDTH / 2 - SIDE_POCKET_WIDTH / 2)))
s3d.chamfer(body, CHAMFER_SIZE, angle=1)