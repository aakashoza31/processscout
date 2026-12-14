import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
THICKNESS = 4.0
FOLD_RADIUS = 0.8
CHAMFER_DIST = 0.5
BASE_HOLE_DIA = 6.0
CSK_DIA = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 30.0
RIB_HEIGHT = 3.0
RIB_THICK = 2.0
RIB_SPACING = 15.0

bar = s3d.at(s3d.box("result", 2 * LEG_LENGTH, THICKNESS, LEG_WIDTH), y=-LEG_WIDTH / 2 + THICKNESS / 2)
s3d.chamfer(bar, CHAMFER_DIST, edges="all", angle=30)
hole_frames = s3d.grid(2, 1, MOUNT_SPACING).move(y=-LEG_WIDTH / 2 + THICKNESS / 2, z=LEG_WIDTH / 2).turn(rx=90)
s3d.hole(bar, MOUNT_HOLE_DIA, on=hole_frames)
rib = s3d.at(s3d.box("rib", RIB_THICK, RIB_SPACING, RIB_HEIGHT), y=-LEG_WIDTH / 2 + THICKNESS / 2 + RIB_SPACING / 2)
bar = s3d.join(bar, rib)