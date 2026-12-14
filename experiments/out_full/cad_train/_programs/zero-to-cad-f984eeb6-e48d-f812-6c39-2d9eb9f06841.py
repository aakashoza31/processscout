import sand3d as s3d

PLATE_LENGTH = 90.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 4.0
PENTAGON_SIDE = 6.0
PENTAGON_SPACING = 12.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0

plate = s3d.box("LaserEtchedPlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")
rib_count = int((PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) // RIB_SPACING) + 1
rib_start = -PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_start + (rib_count - 1) * RIB_SPACING / 2)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET, RIB_HEIGHT), on=rib_frames, z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0), (PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0)])
hole_count = int((PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) // PENTAGON_SPACING) + 1
hole_start = -PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET
pentagonal_tool = s3d.extrude("pentagonal cutter", s3d.polygon(5, PENTAGON_SIDE), PLATE_THICKNESS + RIB_HEIGHT + 2 * EDGE_CHAMFER)
hole_frames = s3d.grid(hole_count, 1, PENTAGON_SPACING).move(x=hole_start + (hole_count - 1) * PENTAGON_SPACING / 2)
s3d.cut(plate, s3d.at(pentagonal_tool, on=hole_frames))