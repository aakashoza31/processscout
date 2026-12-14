import sand3d as s3d

LENGTH = 147.8
WIDTH = 45.26
THICKNESS = 4.445
RIM = 4.0
RECESS = 1.0
BEVEL = 1.25

plate = s3d.extrude("plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
panel_tool = s3d.extrude("panel_tool", s3d.rect(LENGTH - 2 * RIM, WIDTH - 2 * RIM), RECESS)
panel_tool = s3d.at(panel_tool, z=THICKNESS - RECESS)
s3d.cut(plate, panel_tool)
s3d.chamfer(plate, BEVEL, edges="top")