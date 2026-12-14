import sand3d as s3d

JAW_LENGTH = 70
JAW_HEIGHT = 30
BLOCK_THICKNESS = 10
SENSOR_POCKET_WIDTH = 15
SENSOR_POCKET_HEIGHT = 10
SENSOR_POCKET_DEPTH = 6
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 30
MOUNT_HOLE_OFFSET = 10
CHAMFER_DIST = 1
RIB_THICKNESS = 6
RIB_HEIGHT = 5

body = s3d.box("Jaw", JAW_LENGTH, JAW_HEIGHT, BLOCK_THICKNESS)
end = s3d.Frame((JAW_LENGTH / 2, 0, BLOCK_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(SENSOR_POCKET_WIDTH, SENSOR_POCKET_HEIGHT), depth=SENSOR_POCKET_DEPTH, on=end)
hole_frames = [s3d.Frame((0, -MOUNT_HOLE_SPACING / 2, JAW_HEIGHT / 2 - MOUNT_HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, MOUNT_HOLE_SPACING / 2, JAW_HEIGHT / 2 - MOUNT_HOLE_OFFSET), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(body, MOUNT_HOLE_DIA, on=hole_frames)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, JAW_LENGTH / 2, RIB_HEIGHT), z=BLOCK_THICKNESS)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_DIST, edges="side", angle=45)