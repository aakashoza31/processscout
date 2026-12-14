import sand3d as s3d

HOUSING_LENGTH = 80
HOUSING_WIDTH = 50
HOUSING_HEIGHT = 20
WALL_THICKNESS = 4
RIB_WIDTH = 3
RIB_HEIGHT = 5
OVERLAP_DEPTH = 0.5
DOWEL_HOLE_DIAMETER = 6
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 40
CHAMFER_DISTANCE = 0.8

CLEARANCE = WALL_THICKNESS
HOLE_DEPTH = HOUSING_WIDTH + 2 * CLEARANCE

base = s3d.box("housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)
s3d.pocket(base, s3d.rect(HOUSING_LENGTH - 2 * WALL_THICKNESS, HOUSING_WIDTH - 2 * WALL_THICKNESS), depth=HOUSING_HEIGHT - WALL_THICKNESS, on=base.face("top"))
rib = s3d.extrude("peripheral rib", s3d.rect(HOUSING_LENGTH + 2 * RIB_WIDTH, HOUSING_WIDTH + 2 * RIB_WIDTH), RIB_HEIGHT)
rib = s3d.at(rib, z=HOUSING_HEIGHT - OVERLAP_DEPTH)
rib_tool = s3d.extrude("rib opening", s3d.rect(HOUSING_LENGTH, HOUSING_WIDTH), RIB_HEIGHT + CLEARANCE)
rib_tool = s3d.at(rib_tool, z=HOUSING_HEIGHT - OVERLAP_DEPTH)
s3d.cut(rib, rib_tool)
s3d.join(base, rib)
s3d.hole(base, DOWEL_HOLE_DIAMETER, on=(0, 0))
front = s3d.Frame((0, HOUSING_WIDTH / 2, HOUSING_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=HOLE_DEPTH, on=[front.move(x=-MOUNT_HOLE_SPACING / 2), front.move(x=MOUNT_HOLE_SPACING / 2)])
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=45)