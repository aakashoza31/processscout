import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 3.0
CHAMFER_LEN = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 20.0
SIDE_HOLE_DIA = 4.0
SIDE_HOLE_SPACING = 15.0
ENTRANCE_WIDTH = 30.0
ENTRANCE_HEIGHT = 20.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, CHAMFER_LEN, edges="top")
cavity_length = BLOCK_LENGTH - 2 * WALL_THICKNESS
cavity_width = BLOCK_WIDTH - 2 * WALL_THICKNESS
cavity_height = BLOCK_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.box("Interior", cavity_length, cavity_width, cavity_height)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(part, cavity)
entrance = s3d.box("Entrance", BLOCK_LENGTH + 2 * WALL_THICKNESS, ENTRANCE_WIDTH, ENTRANCE_HEIGHT)
entrance = s3d.at(entrance, z=(BLOCK_HEIGHT - ENTRANCE_HEIGHT) / 2)
s3d.cut(part, entrance)
mount_x = int((BLOCK_LENGTH - MOUNT_HOLE_SPACING) // MOUNT_HOLE_SPACING)
mount_y = int((BLOCK_WIDTH - MOUNT_HOLE_SPACING) // MOUNT_HOLE_SPACING)
mount_frames = s3d.grid(mount_x, mount_y, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING).move(x=-BLOCK_LENGTH / 2 + MOUNT_HOLE_SPACING, y=-BLOCK_WIDTH / 2 + MOUNT_HOLE_SPACING)
s3d.hole(part, MOUNT_HOLE_DIA, on=mount_frames, depth=BLOCK_HEIGHT + 2 * WALL_THICKNESS)
side_x = int((BLOCK_LENGTH - SIDE_HOLE_SPACING) // SIDE_HOLE_SPACING)
side_z = int((BLOCK_HEIGHT - SIDE_HOLE_SPACING) // SIDE_HOLE_SPACING)
side_frames = s3d.grid(side_x, side_z, SIDE_HOLE_SPACING, SIDE_HOLE_SPACING).move(x=-BLOCK_LENGTH / 2 + SIDE_HOLE_SPACING, y=0, z=SIDE_HOLE_SPACING - BLOCK_HEIGHT / 2)
side_tool = s3d.at(s3d.cylinder("SideHole", SIDE_HOLE_DIA, BLOCK_WIDTH + 2 * WALL_THICKNESS), rx=90)
s3d.cut(part, s3d.at(side_tool, on=side_frames))