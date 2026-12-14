import sand3d as s3d

OUTER_DIAMETER = 90
INNER_DIAMETER = 30
PULLEY_WIDTH = 10
SHELL_THICKNESS = 2
HOLE_DIAMETER = 8
CHAMFER_SIZE = 0.5

outer = OUTER_DIAMETER / 2
inner = INNER_DIAMETER / 2
cavity_diameter = OUTER_DIAMETER - 2 * SHELL_THICKNESS
cavity_height = PULLEY_WIDTH - 2 * SHELL_THICKNESS
hole_center_radius = (outer + inner) / 2
cutter_depth = PULLEY_WIDTH + 2 * SHELL_THICKNESS

pulley = s3d.cylinder("pulley", OUTER_DIAMETER, PULLEY_WIDTH)
cavity = s3d.at(s3d.cylinder("cavity", cavity_diameter, cavity_height), z=SHELL_THICKNESS)
s3d.cut(pulley, cavity)
hub = s3d.cylinder("hub", INNER_DIAMETER, PULLEY_WIDTH)
s3d.join(pulley, hub)
s3d.hole(pulley, HOLE_DIAMETER, depth=cutter_depth, on=s3d.ring(3, hole_center_radius))
s3d.chamfer(pulley, CHAMFER_SIZE, edges="top")