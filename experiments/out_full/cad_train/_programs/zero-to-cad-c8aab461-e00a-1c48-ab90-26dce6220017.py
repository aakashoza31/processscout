import sand3d as s3d
LEVER_LENGTH = 80
LEVER_WIDTH = 20
LEVER_THICKNESS = 10
PIVOT_HOLE_DIAMETER = 8
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING = 30
RIB_HEIGHT = 5
RIB_WIDTH = 6
RIB_SPACING = 15
CUTOUT_START_WIDTH = 12
CUTOUT_END_WIDTH = 4
CUTOUT_OFFSET = 5
CHAMFER_SIZE = 1

lever = s3d.box("Lever", LEVER_WIDTH, LEVER_THICKNESS, LEVER_LENGTH)
s3d.hole(lever, PIVOT_HOLE_DIAMETER, on=s3d.Frame((0, -LEVER_THICKNESS / 2, 10), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(lever, MOUNT_HOLE_DIAMETER, on=s3d.Frame((0, -LEVER_THICKNESS / 2, 40), normal=(0, -1, 0), up=(0, 0, 1)))
cutout_x = LEVER_WIDTH / 2 - CUTOUT_OFFSET - CUTOUT_START_WIDTH / 2
start = s3d.at(s3d.rect(CUTOUT_START_WIDTH, LEVER_THICKNESS), x=cutout_x, z=20)
end = s3d.at(s3d.rect(CUTOUT_END_WIDTH, LEVER_THICKNESS), x=cutout_x, z=60)
cutout = s3d.loft("Cutout", start, end)
s3d.cut(lever, cutout)
s3d.chamfer(lever, CHAMFER_SIZE, edges="side", angle=45)