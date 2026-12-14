import sand3d as s3d

OVERALL_WIDTH = 60
OVERALL_HEIGHT = 30
WALL_THICKNESS = 4
BASE_THICKNESS = 6
LENGTH = 80
HOLE_DIAMETER = 5
HOLE_SPACING = 15
HOLE_COUNT = 3
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 5
CHAMFER_SIZE = 1
RIB_THICKNESS = 3
RIB_HEIGHT = 8
POCKET_WIDTH = 20
POCKET_DEPTH = 4

channel = s3d.extrude("Channel", s3d.poly([(-30, -15), (30, -15), (30, 15), (26, 15), (26, -9), (-26, -9), (-26, 15), (-30, 15)], chamfer=CHAMFER_SIZE), LENGTH)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, LENGTH), y=-5)
s3d.join(channel, rib)
pocket = s3d.at(s3d.box("Pocket", POCKET_WIDTH, POCKET_DEPTH, LENGTH / 2), y=-7, z=LENGTH / 4)
s3d.cut(channel, pocket)
wall_holes = s3d.grid(HOLE_COUNT, 1, 0, HOLE_SPACING, on=s3d.Frame((0, 13.5, 40), normal=(1, 0, 0), up=(0, 0, 1)).offset(-40))
s3d.hole(channel, HOLE_DIAMETER, on=wall_holes)
mount_holes = [s3d.Frame((0, 4, 40), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, -4, 40), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(channel, MOUNT_HOLE_DIAMETER, on=mount_holes)