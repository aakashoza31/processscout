import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_THICKNESS = 8.0
SHELL_WALL = 3.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0
RIB_MARGIN = 10.0
HOLE_DIAMETER = 20.0
CHAMFER_SIZE = 1.5

inner_width = OUTER_WIDTH - 2 * SHELL_WALL
inner_depth = OUTER_DEPTH - 2 * SHELL_WALL
rib_height = OUTER_THICKNESS - 2 * SHELL_WALL
inner_face_x = OUTER_WIDTH / 2 - SHELL_WALL - RIB_THICKNESS / 2

frame = s3d.box("frame", OUTER_WIDTH, OUTER_DEPTH, OUTER_THICKNESS)
s3d.pocket(frame, s3d.rect(inner_width, inner_depth), depth=OUTER_THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, rib_height), x=inner_face_x, z=SHELL_WALL, on=s3d.grid(1, 2, 0, RIB_SPACING))
s3d.join(frame, ribs)
s3d.chamfer(frame, CHAMFER_SIZE, edges="side")