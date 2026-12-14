import sand3d as s3d
OUTER_DIAMETER = 80.0
PULLEY_WIDTH = 20.0
WALL_THICKNESS = 4.0
BORE_DIAMETER = 20.0
KEY_WIDTH = 6.0
KEY_LENGTH = 40.0
KEY_DEPTH = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_ANGLE = 30.0

base = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
cavity = s3d.at(s3d.cylinder("Shell cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, PULLEY_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, BORE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
key_center_offset = OUTER_DIAMETER / 2 - WALL_THICKNESS - KEY_DEPTH / 2
key = s3d.at(s3d.box("Keyway cutter", KEY_WIDTH, KEY_LENGTH, PULLEY_WIDTH), x=key_center_offset)
s3d.cut(base, key)
outer_rib_center = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
outer_tool = s3d.box("Outer rib cutter", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS)
outer_frames = s3d.ring(3, outer_rib_center, start=-RIB_ANGLE, angle=2 * RIB_ANGLE)
s3d.cut(base, s3d.at(outer_tool, on=outer_frames))
inner_rib_depth = PULLEY_WIDTH - WALL_THICKNESS
inner_tool = s3d.box("Inner rib cutter", RIB_WIDTH, RIB_HEIGHT, inner_rib_depth)
inner_frames = s3d.ring(3, BORE_DIAMETER / 2, start=-RIB_ANGLE, angle=2 * RIB_ANGLE)
s3d.cut(base, s3d.at(inner_tool, on=inner_frames, z=WALL_THICKNESS))