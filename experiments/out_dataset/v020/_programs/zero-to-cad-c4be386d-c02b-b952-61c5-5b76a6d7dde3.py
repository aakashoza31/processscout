import sand3d as s3d
LEAF_LENGTH = 60.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
GRIP_DIAMETER = 16.0
KNURL_PITCH = 2.5
KNURL_DEPTH = 0.5
BORE_DIAMETER = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 20.0
TAB_WIDTH = 12.0
TAB_LENGTH = 12.0
RIB_THICKNESS = LEAF_THICKNESS / 4
CHAMFER_SIZE = 0.4
RIB_OVERLAP = CHAMFER_SIZE / 10
BASE_LIFT = RIB_THICKNESS - RIB_OVERLAP

part = s3d.at(s3d.extrude("leaf", s3d.rect(LEAF_WIDTH, LEAF_LENGTH), LEAF_THICKNESS), z=BASE_LIFT)
grip = s3d.at(s3d.cylinder("grip", GRIP_DIAMETER, LEAF_THICKNESS), z=BASE_LIFT)
s3d.join(part, grip)
tab_center_y = LEAF_LENGTH / 2 - TAB_LENGTH / 2
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, LEAF_THICKNESS), y=tab_center_y, z=BASE_LIFT)
s3d.join(part, tab)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING).move(y=tab_center_y))
s3d.hole(part, BORE_DIAMETER)
rib = s3d.box("rib", LEAF_WIDTH / 8, LEAF_LENGTH, RIB_THICKNESS + RIB_OVERLAP)
ribs = s3d.at(rib, on=s3d.grid(2, 1, LEAF_WIDTH / 2), z=0)
s3d.join(part, ribs)
s3d.hole(part, KNURL_DEPTH * 2, on=[(-7.5, 0), (-5, -5), (-5, -2.5), (-5, 0), (-5, 2.5), (-5, 5), (-2.5, -7.5), (-2.5, -5), (-2.5, -2.5)])
s3d.hole(part, KNURL_DEPTH * 2, on=[(-2.5, 0), (-2.5, 2.5), (-2.5, 5), (-2.5, 7.5), (0, -7.5), (0, -5), (0, -2.5), (0, 2.5), (0, 5)])
s3d.hole(part, KNURL_DEPTH * 2, on=[(0, 7.5), (2.5, -7.5), (2.5, -5), (2.5, -2.5), (2.5, 0), (2.5, 2.5), (2.5, 5), (2.5, 7.5), (5, -5)])
s3d.hole(part, KNURL_DEPTH * 2, on=[(5, -2.5), (5, 0), (5, 2.5), (5, 5), (7.5, -2.5), (7.5, 0), (7.5, 2.5)])
s3d.chamfer(part, CHAMFER_SIZE, angle=10)