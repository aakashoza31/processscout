import sand3d as s3d

OUTER_FLAT_TO_FLAT = 80.0
WALL_THICKNESS = 5.0
DEPTH = 30.0
CHAMFER = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 20.0
PISTON_DIA = 30.0
PISTON_LENGTH = 20.0
SPLIT_GAP = 2.0

part = s3d.extrude("Part", s3d.polygon(8, OUTER_FLAT_TO_FLAT), DEPTH)
part = s3d.at(part, rz=22.5)
s3d.chamfer(part, CHAMFER, edges="side")
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
chamber = s3d.at(s3d.cylinder("Piston chamber", PISTON_DIA, PISTON_LENGTH), z=(DEPTH - PISTON_LENGTH) / 2)
s3d.cut(part, chamber)
split = s3d.extrude("Split seam tool", s3d.rect(OUTER_FLAT_TO_FLAT, SPLIT_GAP), DEPTH / 2)
s3d.cut(part, split)