import sand3d as s3d

PLATE_LENGTH = 90
PLATE_WIDTH = 80
PLATE_THICKNESS = 6
RIB_WIDTH = 12
RIB_CROSS_ARM_LENGTH = 30
RIB_HEIGHT = 6
POCKET_LENGTH = 30
POCKET_WIDTH = 30
POCKET_DEPTH = 4
HOLE_DIAMETER = 12
HOLE_OFFSET = 25
CHAMFER_DISTANCE = 0.8

part = s3d.extrude("Part", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
rib_x = s3d.at(s3d.extrude("Rib arm X", s3d.rect(RIB_CROSS_ARM_LENGTH * 2, RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.extrude("Rib arm Y", s3d.rect(RIB_WIDTH, RIB_CROSS_ARM_LENGTH * 2), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(part, rib_x, rib_y)
pocket_tool = s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), RIB_HEIGHT + POCKET_DEPTH), z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.cut(part, pocket_tool)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")