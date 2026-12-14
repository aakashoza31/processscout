import sand3d as s3d

HEX_SIDE = 20.0
PIPE_LENGTH = 80.0
WALL_THICKNESS = 5.0
CENTRAL_BORE_DIAMETER = 15.0
LIP_CHAMFER = 2.0

outer = s3d.extrude("Hexagonal shell", s3d.polygon(6, 2 * HEX_SIDE), PIPE_LENGTH)
inner_apothem = HEX_SIDE * 0.866 - WALL_THICKNESS
inner_radius = inner_apothem / 0.866
cavity = s3d.at(s3d.extrude("Inner cavity", s3d.polygon(6, 2 * inner_radius), PIPE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, CENTRAL_BORE_DIAMETER)
s3d.chamfer(outer, LIP_CHAMFER, edges="top bottom")