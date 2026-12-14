import sand3d as s3d

OUTER_WIDTH = 70
KNOB_HEIGHT = 30
OUTER_SHELL_THICKNESS = 6
WALL_THICKNESS = 2
INNER_CORE_DIAMETER = 50
SLOT_WIDTH = 12
SLOT_HEIGHT = 6
SLOT_DEPTH = 4
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 3
HOLE_DEPTH = 4
HOLE_SPACING = 12
NUM_HOLES = 4

shell = s3d.extrude("shell", s3d.rect(OUTER_WIDTH, KNOB_HEIGHT, chamfer=CHAMFER_SIZE), OUTER_SHELL_THICKNESS)
cavity = s3d.at(s3d.box("cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, KNOB_HEIGHT - 2 * WALL_THICKNESS, OUTER_SHELL_THICKNESS + 2), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
slot_x = -OUTER_WIDTH / 2 + SLOT_WIDTH / 2
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH), x=slot_x, z=OUTER_SHELL_THICKNESS - SLOT_DEPTH / 2)
s3d.cut(shell, slot)
core = s3d.at(s3d.cylinder("core", INNER_CORE_DIAMETER, KNOB_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS / 2)
side_holes = [s3d.Frame((INNER_CORE_DIAMETER / 2, 0, KNOB_HEIGHT - WALL_THICKNESS + z), normal=(1, 0, 0)) for z in [-18, -6]]
s3d.hole(core, HOLE_DIAMETER, depth=HOLE_DEPTH, on=side_holes)
s3d.join(shell, core)