import sand3d as s3d

LEG1_LENGTH = 80.0
LEG2_LENGTH = 60.0
THICKNESS = 12.0
BRACKET_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
HOLES_PER_LEG = 4
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 4.0
CHAMFER_SIZE = 1.5

base = s3d.extrude("LBracketBase", s3d.poly([(-LEG1_LENGTH / 2, - (LEG2_LENGTH + THICKNESS) / 2), (LEG1_LENGTH / 2, -(LEG2_LENGTH + THICKNESS) / 2), (LEG1_LENGTH / 2, THICKNESS - (LEG2_LENGTH + THICKNESS) / 2), (THICKNESS - LEG1_LENGTH / 2, THICKNESS - (LEG2_LENGTH + THICKNESS) / 2), (THICKNESS - LEG1_LENGTH / 2, (LEG2_LENGTH + THICKNESS) / 2), (-LEG1_LENGTH / 2, (LEG2_LENGTH + THICKNESS) / 2)]), BRACKET_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE)
rib_profile = s3d.poly([(-LEG1_LENGTH / 2 + THICKNESS, THICKNESS - (LEG2_LENGTH + THICKNESS) / 2), (-LEG1_LENGTH / 2 + THICKNESS + RIB_WIDTH, THICKNESS - (LEG2_LENGTH + THICKNESS) / 2), (-LEG1_LENGTH / 2 + THICKNESS, THICKNESS + RIB_WIDTH - (LEG2_LENGTH + THICKNESS) / 2)])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), z=BRACKET_THICKNESS - RIB_HEIGHT)
s3d.join(base, rib)
edge_margin = THICKNESS
h_spacing = (LEG1_LENGTH - 2 * edge_margin) / (HOLES_PER_LEG + 1)
v_spacing = (LEG2_LENGTH - 2 * edge_margin) / (HOLES_PER_LEG + 1)
holes = [(-LEG1_LENGTH / 2 + edge_margin + h_spacing, THICKNESS / 2 - (LEG2_LENGTH + THICKNESS) / 2), (-LEG1_LENGTH / 2 + edge_margin + 2 * h_spacing, THICKNESS / 2 - (LEG2_LENGTH + THICKNESS) / 2), (-LEG1_LENGTH / 2 + edge_margin + 3 * h_spacing, THICKNESS / 2 - (LEG2_LENGTH + THICKNESS) / 2), (-LEG1_LENGTH / 2 + edge_margin + 4 * h_spacing, THICKNESS / 2 - (LEG2_LENGTH + THICKNESS) / 2), (THICKNESS / 2 - LEG1_LENGTH / 2, edge_margin + v_spacing - (LEG2_LENGTH + THICKNESS) / 2), (THICKNESS / 2 - LEG1_LENGTH / 2, edge_margin + 2 * v_spacing - (LEG2_LENGTH + THICKNESS) / 2), (THICKNESS / 2 - LEG1_LENGTH / 2, edge_margin + 3 * v_spacing - (LEG2_LENGTH + THICKNESS) / 2), (THICKNESS / 2 - LEG1_LENGTH / 2, edge_margin + 4 * v_spacing - (LEG2_LENGTH + THICKNESS) / 2)]
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=holes)
