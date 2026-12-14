import sand3d as s3d

BODY_LENGTH = 80.0
BODY_OUTER_DIA = 40.0
WALL_THICKNESS = 5.0
INLET_DIA = 15.0
INLET_CHAMFER = 2.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 6.0
POCKET_OFFSET = 20.0
CHAMFER_SIZE = 1.0

outer_radius = BODY_OUTER_DIA / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("ValveBody", BODY_OUTER_DIA, BODY_LENGTH)
inner = s3d.at(s3d.cylinder("cavity", inner_radius * 2, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, inner)
inlet_frame = s3d.Frame((outer_radius - INLET_CHAMFER, POCKET_OFFSET, BODY_LENGTH / 2), normal=(1, 0, 0))
s3d.hole(body, INLET_DIA, on=inlet_frame)
pocket_frame = s3d.Frame((outer_radius - WALL_THICKNESS - POCKET_DEPTH, POCKET_OFFSET, 0), normal=(1, 0, 0))
pocket_tool = s3d.extrude("pocket", s3d.rect(POCKET_HEIGHT, POCKET_WIDTH), POCKET_DEPTH, on=pocket_frame)
s3d.cut(body, pocket_tool)