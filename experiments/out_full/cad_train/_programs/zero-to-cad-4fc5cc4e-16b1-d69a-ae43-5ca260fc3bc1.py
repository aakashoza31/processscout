import sand3d as s3d

OUTER_DEPTH = 80.0
OUTER_HEIGHT = 30.0
CHANNEL_LENGTH = 60.0
WALL_THICKNESS = 1.0
SLOT_WIDTH = 30.0
SLOT_DEPTH = 8.0
SLOT_OFFSET_FROM_TOP = 5.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 4

part = s3d.box("channel", CHANNEL_LENGTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("shell cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
panel = s3d.at(s3d.box("panel recess", OUTER_DEPTH - 2 * WALL_THICKNESS, 2 * WALL_THICKNESS, OUTER_HEIGHT - WALL_THICKNESS), y=OUTER_DEPTH / 2 - WALL_THICKNESS / 2, z=OUTER_HEIGHT / 2)
s3d.cut(part, panel)
slot_center_z = OUTER_HEIGHT / 2 + OUTER_HEIGHT / 2 - SLOT_OFFSET_FROM_TOP - SLOT_WIDTH / 2
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS, SLOT_DEPTH), y=-OUTER_DEPTH / 2 + SLOT_DEPTH / 2, z=slot_center_z - SLOT_DEPTH / 2)
s3d.cut(part, slot)
hole_spacing = CHANNEL_LENGTH / (HOLE_COUNT + 1)
hole_z = OUTER_HEIGHT / 2 + OUTER_HEIGHT / 2 - SLOT_OFFSET_FROM_TOP - SLOT_WIDTH / 2
frames = [s3d.Frame((x, 0, hole_z), normal=(0, 1, 0), up=(1, 0, 0)) for x in (-1.5 * hole_spacing, -0.5 * hole_spacing, 0.5 * hole_spacing, 1.5 * hole_spacing)]
s3d.hole(part, HOLE_DIAMETER, on=frames)