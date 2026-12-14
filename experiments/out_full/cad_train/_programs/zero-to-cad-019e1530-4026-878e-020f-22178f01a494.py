import sand3d as s3d

HEX_FLAT_TO_FLAT = 80
HEX_THICKNESS = 10
SHELL_THICKNESS = 3
HOLE_DIAMETER = 6
HOLES_PER_SIDE = 3
HOLE_EDGE_MARGIN = 5
CHAMFER_DISTANCE = 1

outer = s3d.transform(s3d.extrude("Hex shell", s3d.polygon(6, 2 * HEX_FLAT_TO_FLAT / 3**0.5), HEX_THICKNESS), rz=30)
inner = s3d.transform(s3d.extrude("Cavity", s3d.polygon(6, 2 * (HEX_FLAT_TO_FLAT - 2 * SHELL_THICKNESS) / 3**0.5), HEX_THICKNESS - 2 * SHELL_THICKNESS), rz=30)
inner = s3d.at(inner, z=SHELL_THICKNESS)
s3d.cut(outer, inner)
SIDE_OFFSET = HEX_FLAT_TO_FLAT / 2 - SHELL_THICKNESS - HOLE_EDGE_MARGIN
SIDE_LENGTH = HEX_FLAT_TO_FLAT - 2 * HOLE_EDGE_MARGIN
HOLE_SPACING = SIDE_LENGTH / (HOLES_PER_SIDE - 1)
frames = s3d.ring(6, SIDE_OFFSET).move(y=-HOLE_SPACING).move(z=0)
frames = [f for f in frames]
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(HOLES_PER_SIDE, 1, HOLE_SPACING).move(z=0))