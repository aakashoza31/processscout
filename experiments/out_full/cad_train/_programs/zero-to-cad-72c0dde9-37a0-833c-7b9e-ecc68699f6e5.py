import sand3d as s3d

LENGTH = 80.0
OUTER_WIDTH = 30.0
OUTER_HEIGHT = 20.0
INNER_WIDTH = 24.0
INNER_HEIGHT = 14.0
WALL_THICKNESS = 3.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 4.0
SLOT_WIDTH = 2.0
SLOT_DEPTH = 12.0
CHAMFER = 1.0

outer_profile = s3d.poly([(-OUTER_WIDTH / 2, -OUTER_HEIGHT / 2), (OUTER_WIDTH / 2 - NOTCH_WIDTH, -OUTER_HEIGHT / 2), (OUTER_WIDTH / 2 - NOTCH_WIDTH, -OUTER_HEIGHT / 2 + NOTCH_DEPTH), (OUTER_WIDTH / 2, -OUTER_HEIGHT / 2 + NOTCH_DEPTH), (OUTER_WIDTH / 2, OUTER_HEIGHT / 2), (-OUTER_WIDTH / 2, OUTER_HEIGHT / 2)])
socket = s3d.extrude("Socket", outer_profile, LENGTH)
s3d.chamfer(socket, CHAMFER, edges="bottom")

inner_notch_width = max(NOTCH_WIDTH - 2 * WALL_THICKNESS, 0.5)
inner_notch_depth = max(NOTCH_DEPTH - WALL_THICKNESS, 0.5)
inner_profile = s3d.poly([(-INNER_WIDTH / 2, -INNER_HEIGHT / 2), (INNER_WIDTH / 2 - inner_notch_width, -INNER_HEIGHT / 2), (INNER_WIDTH / 2 - inner_notch_width, -INNER_HEIGHT / 2 + inner_notch_depth), (INNER_WIDTH / 2, -INNER_HEIGHT / 2 + inner_notch_depth), (INNER_WIDTH / 2, INNER_HEIGHT / 2), (-INNER_WIDTH / 2, INNER_HEIGHT / 2)])
cavity = s3d.extrude("InnerCavity", inner_profile, LENGTH + 2 * WALL_THICKNESS)
s3d.at(cavity, z=-WALL_THICKNESS)
s3d.cut(socket, cavity)

slot_x = INNER_WIDTH / 2 + WALL_THICKNESS / 2
slot_cutter = s3d.box("SlotCutter", WALL_THICKNESS * 2, SLOT_WIDTH, SLOT_DEPTH)
slot_frames = [s3d.Frame((slot_x, 0, LENGTH / 4 - SLOT_DEPTH / 2)), s3d.Frame((slot_x, 0, LENGTH / 2 - SLOT_DEPTH / 2)), s3d.Frame((slot_x, 0, 3 * LENGTH / 4 - SLOT_DEPTH / 2))]
slots = s3d.at(slot_cutter, on=slot_frames)
s3d.cut(socket, slots)