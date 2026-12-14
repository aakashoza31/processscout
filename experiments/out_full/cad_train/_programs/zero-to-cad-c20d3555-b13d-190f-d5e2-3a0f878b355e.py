import sand3d as s3d

LENGTH = 80.0
HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 4.0
WEB_THICKNESS = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_EDGE_MARGIN = 6.0
CHAMFER_DIM = 1.0

outer_x = FLANGE_WIDTH / 2
outer_y = HEIGHT / 2
inner_x = WEB_THICKNESS / 2
inner_y = FLANGE_THICKNESS / 2
chamfer_x = outer_x - CHAMFER_DIM
chamfer_y = outer_y - CHAMFER_DIM
profile = [(-chamfer_x, -outer_y), (chamfer_x, -outer_y), (outer_x, -chamfer_y), (outer_x, -inner_y), (inner_x, -inner_y), (inner_x, inner_y), (outer_x, inner_y), (outer_x, chamfer_y), (chamfer_x, outer_y), (-chamfer_x, outer_y), (-outer_x, chamfer_y), (-outer_x, inner_y), (-inner_x, inner_y), (-inner_x, -inner_y), (-outer_x, -inner_y), (-outer_x, -chamfer_y)]
beam = s3d.extrude("I_beam", s3d.poly(profile), LENGTH)
hole_count = int((LENGTH - 2 * HOLE_EDGE_MARGIN) // HOLE_SPACING) + 1
hole_positions = [HOLE_EDGE_MARGIN + i * HOLE_SPACING for i in range(hole_count)]
frames = [s3d.Frame((0, 0, z), normal=(0, 1, 0)) for z in hole_positions]
s3d.hole(beam, HOLE_DIAMETER, on=frames, depth=HEIGHT + 2 * FLANGE_THICKNESS)
