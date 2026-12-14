import sand3d as s3d
OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
SHELL_THICKNESS = 4.0
HINGE_WIDTH = 12.0
HINGE_HEIGHT = 30.0
HINGE_DEPTH = 6.0
VENT_WIDTH = 30.0
VENT_HEIGHT = 10.0
VENT_SPACING = 12.0
VENT_COUNT = 3
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_DIST = 0.5
inner_width = OUTER_WIDTH - 2 * SHELL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * SHELL_THICKNESS
vent_cut_depth = SHELL_THICKNESS + 0.5
base = s3d.at(s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), SHELL_THICKNESS), y=-3, z=13)
opening = s3d.at(s3d.box("Frame opening", inner_width, inner_height, SHELL_THICKNESS + SHELL_THICKNESS), y=-3, z=11)
s3d.cut(base, opening)
hinge = s3d.at(s3d.box("Hinge", HINGE_WIDTH, HINGE_DEPTH, HINGE_HEIGHT), y=OUTER_HEIGHT / 2 + HINGE_DEPTH / 2 - 3)
s3d.join(base, hinge)
vents = s3d.box("Vent cutter", vent_cut_depth, VENT_WIDTH, VENT_HEIGHT)
vent_frames = [s3d.Frame((0, -3, 3)), s3d.Frame((0, -3, 15)), s3d.Frame((0, -3, 27))]
vents = s3d.at(vents, x=OUTER_WIDTH / 2 - vent_cut_depth / 2, z=-VENT_HEIGHT / 2, on=vent_frames)
s3d.cut(base, vents)
s3d.chamfer(base, CHAMFER_DIST)