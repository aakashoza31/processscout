import sand3d as s3d

SHAFT_DIAMETER = 30.0
WALL_THICKNESS = 10.0
COLLAR_LENGTH = 20.0
GAP_WIDTH = 1.0
CHAMFER_ANGLE_DEG = 30.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 12.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = WALL_THICKNESS * 0.6

outer_radius = SHAFT_DIAMETER / 2 + WALL_THICKNESS
inner_radius = SHAFT_DIAMETER / 2
hole_x = outer_radius - WALL_THICKNESS / 2

collar = s3d.cylinder("Collar", outer_radius * 2, COLLAR_LENGTH)
s3d.hole(collar, SHAFT_DIAMETER, depth=COLLAR_LENGTH)
gap = s3d.box("Split gap", GAP_WIDTH, outer_radius * 2 + 2, COLLAR_LENGTH + 2)
s3d.cut(collar, gap)
hole_tool = s3d.cylinder("Mounting hole", MOUNT_HOLE_DIAMETER, COLLAR_LENGTH + 2)
s3d.cut(collar, s3d.at(hole_tool, on=s3d.grid(2, 1, 2 * hole_x)))
rib = s3d.cylinder("Internal rib", (inner_radius + WALL_THICKNESS / 2) * 2, 1.0)
rib = s3d.at(rib, z=COLLAR_LENGTH / 2)
opening = s3d.box("Rib opening", RIB_WIDTH, RIB_THICKNESS, 3.0)
opening = s3d.at(opening, z=COLLAR_LENGTH / 2 - 1)
s3d.cut(rib, opening)
s3d.join(collar, rib)