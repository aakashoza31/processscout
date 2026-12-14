import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
HUB_HEIGHT = 12.0
SHELL_THICKNESS = 2.0
SPLIT_GAP_ANGLE = 30.0
SET_SCREW_HOLE_DIA = 3.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 4.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
set_screw_radius = inner_radius + (OUTER_DIAMETER - INNER_DIAMETER) / 4
cavity_depth = HUB_HEIGHT - 2 * SHELL_THICKNESS
cutter_depth = HUB_HEIGHT + 2 * SHELL_THICKNESS

body = s3d.cylinder("hub", OUTER_DIAMETER, HUB_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, cavity_depth), z=SHELL_THICKNESS)
s3d.cut(body, cavity)
gap = s3d.box("split cutter", outer_radius * 2, SHELL_THICKNESS * 2, HUB_HEIGHT * 2)
gap = s3d.at(gap, ry=SPLIT_GAP_ANGLE / 4)
s3d.cut(body, gap)
s3d.hole(body, SET_SCREW_HOLE_DIA, depth=cutter_depth, on=s3d.ring(5, set_screw_radius))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, inner_radius + 5), HUB_HEIGHT / 2)
ribs = s3d.at(rib, x=inner_radius, on=s3d.ring(4, inner_radius))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=45)
