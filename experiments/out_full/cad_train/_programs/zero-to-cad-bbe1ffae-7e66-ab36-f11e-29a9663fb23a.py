import sand3d as s3d
HANDLE_LENGTH = 80
HANDLE_WIDTH = 30
HANDLE_HEIGHT = 20
WALL_THICKNESS = 3
FILLET_RADIUS = 2
BLIND_HOLE_DIAMETER = 4
BLIND_HOLE_DEPTH = 12
HOLE_ROWS = 2
HOLE_COLS = 3
cyl_center_y = HANDLE_HEIGHT / 2 - HANDLE_WIDTH / 2
outer = s3d.extrude("outer", s3d.rect(HANDLE_WIDTH, HANDLE_HEIGHT), HANDLE_LENGTH)
round_end = s3d.at(s3d.cylinder("round_end", HANDLE_WIDTH, HANDLE_LENGTH), y=cyl_center_y)
s3d.join(outer, round_end)
inner_width = HANDLE_WIDTH - 2 * WALL_THICKNESS
inner_height = HANDLE_HEIGHT - 2 * WALL_THICKNESS
inner_length = HANDLE_LENGTH - 2 * WALL_THICKNESS
inner_radius = HANDLE_WIDTH / 2 - WALL_THICKNESS
cavity = s3d.extrude("cavity", s3d.rect(inner_width, inner_height), inner_length)
inner_round = s3d.at(s3d.cylinder("inner_round", 2 * inner_radius, inner_length), y=cyl_center_y)
s3d.join(cavity, inner_round)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
outer = s3d.at(outer, y=-cyl_center_y)
hole_spacing_x = (HANDLE_WIDTH - 2 * WALL_THICKNESS - BLIND_HOLE_DIAMETER) / (HOLE_COLS - 1)
hole_spacing_z = (HANDLE_HEIGHT - 2 * WALL_THICKNESS - BLIND_HOLE_DIAMETER) / (HOLE_ROWS - 1)
hole_frame = s3d.Frame((0, HANDLE_HEIGHT / 2 - cyl_center_y, HANDLE_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, hole_spacing_x, hole_spacing_z, on=hole_frame)
s3d.hole(outer, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=hole_frames)
s3d.fillet(outer, FILLET_RADIUS, edges="top")