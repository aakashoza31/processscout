import sand3d as s3d

HANDLE_LENGTH = 80.0
OUTER_RADIUS = 15.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 6.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 6.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
CHAMFER_SIZE = 1.0

handle = s3d.cylinder("Handle", OUTER_RADIUS * 2, HANDLE_LENGTH)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, HANDLE_LENGTH, SLOT_DEPTH + CHAMFER_SIZE * 2), x=OUTER_RADIUS - SLOT_DEPTH / 2, z=-CHAMFER_SIZE)
s3d.cut(handle, slot)
s3d.hole(handle, HOLE_DIAMETER)
rib = s3d.tube("Rib", (OUTER_RADIUS + RIB_HEIGHT) * 2, 2 * (OUTER_RADIUS - 0.01), RIB_THICKNESS)
rib_frames = [s3d.Frame((0, 0, z)) for z in (5, 15, 25, 35, 45, 55, 65, 75)]
ribs = s3d.at(rib, on=rib_frames)
s3d.join(handle, ribs)
s3d.chamfer(handle, CHAMFER_SIZE, edges="top")