import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
SLOT_OFFSET_FROM_FRONT = 5.0
GRIP_RECESS_WIDTH = 20.0
GRIP_RECESS_DEPTH = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 1.0

jaw = s3d.box("Jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
s3d.chamfer(jaw, CHAMFER_DISTANCE)
slot_center_x = -JAW_LENGTH / 2 + SLOT_OFFSET_FROM_FRONT + SLOT_LENGTH / 2
slot_cut_depth = JAW_THICKNESS / 2
slot_tool = s3d.at(s3d.box("Side slot cutter", SLOT_LENGTH, slot_cut_depth + CHAMFER_DISTANCE, SLOT_WIDTH), x=slot_center_x, y=JAW_WIDTH / 2 - slot_cut_depth / 2, z=JAW_THICKNESS / 2 - SLOT_WIDTH / 2)
s3d.cut(jaw, slot_tool)
rib_length = JAW_WIDTH - 2 * MOUNT_HOLE_OFFSET
pocket_tool = s3d.at(s3d.box("Grip recess cutter", GRIP_RECESS_WIDTH, rib_length, GRIP_RECESS_DEPTH + CHAMFER_DISTANCE), z=JAW_THICKNESS - GRIP_RECESS_DEPTH)
s3d.cut(jaw, pocket_tool)
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, JAW_LENGTH - 2 * MOUNT_HOLE_OFFSET))
rib_count = int(JAW_LENGTH // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-RIB_SPACING / 6))
s3d.join(jaw, ribs)