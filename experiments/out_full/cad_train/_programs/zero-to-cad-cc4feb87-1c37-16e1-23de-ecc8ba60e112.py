import sand3d as s3d
ARM_LENGTH = 90
ARM_WIDTH = 30
ARM_HEIGHT = 20
WALL_THICKNESS = 2
PIVOT_HOLE_DIAMETER = 10
VENT_SLOT_WIDTH = 4
VENT_SLOT_HEIGHT = 10
VENT_ROWS = 4
VENT_SPACING = 12
CHAMFER_DIST = 1
inner_width = ARM_WIDTH - 2 * WALL_THICKNESS
inner_length = ARM_LENGTH - 2 * WALL_THICKNESS
inner_height = ARM_HEIGHT - 2 * WALL_THICKNESS
cutter_extra_depth = WALL_THICKNESS
vent_cutter_depth = ARM_WIDTH + 2 * cutter_extra_depth
arm = s3d.box("Arm", ARM_WIDTH, ARM_LENGTH, ARM_HEIGHT)
s3d.chamfer(arm, CHAMFER_DIST, edges="all")
inner = s3d.at(s3d.box("Hollow Cutter", inner_width, inner_length, inner_height), z=WALL_THICKNESS)
s3d.cut(arm, inner)
s3d.hole(arm, PIVOT_HOLE_DIAMETER, on=s3d.Frame((0, 0, ARM_HEIGHT / 2), normal=(0, 1, 0)))
vent = s3d.at(s3d.box("Vent Cutter", vent_cutter_depth, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), z=ARM_HEIGHT / 2)
s3d.cut(arm, s3d.at(vent, on=s3d.grid(1, VENT_ROWS, 0, VENT_SPACING).move(y=VENT_SPACING * (VENT_ROWS - 1) / 2)))