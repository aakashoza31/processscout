import sand3d as s3d
OUTER_RADIUS = 45.0
HUB_RADIUS = 14.0
SHAFT_RADIUS = 12.0
WIDTH = 20.0
GROOVE_DEPTH = 3.0
GROOVE_WIDTH = 4.0
GROOVE_CENTER_Z = WIDTH / 2.0
SET_SCREW_RADIUS = 2.0
SET_SCREW_OFFSET = 8.0
SPRING_RETAINER_RADIUS = OUTER_RADIUS + 5.0
SPRING_RETAINER_THICKNESS = 2.0
CHAMFER_SIZE = 1.0

pulley = s3d.cylinder("pulley", OUTER_RADIUS * 2, WIDTH)
s3d.hole(pulley, HUB_RADIUS * 2)
screw = s3d.at(s3d.cylinder("set screw cutter", SET_SCREW_RADIUS * 2, WIDTH), x=WIDTH / 2, y=SET_SCREW_OFFSET, z=0, ry=90, anchor="center")
s3d.cut(pulley, screw)
groove_tool = s3d.at(s3d.cylinder("groove cutter", (OUTER_RADIUS - GROOVE_DEPTH) * 2, GROOVE_WIDTH), z=GROOVE_CENTER_Z - GROOVE_WIDTH / 2)
s3d.cut(pulley, groove_tool)
retainer = s3d.at(s3d.cylinder("spring retainer", SPRING_RETAINER_RADIUS * 2, SPRING_RETAINER_THICKNESS), z=GROOVE_CENTER_Z - SPRING_RETAINER_THICKNESS / 2)
s3d.join(pulley, retainer)
s3d.chamfer(pulley, CHAMFER_SIZE, edges="top")