import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 8.0
SHELL_THICKNESS = 1.5
TOP_PLATE_THICKNESS = 0.5
FRAME_HEIGHT = 12.0
HEX_OUTER_DIA = 60.0
HEX_INNER_DIA = 48.0
CLEARANCE_HOLE_DIA = 6.0
EDGE_CHAMFER = 0.8
GRID_SPACING = 20.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=EDGE_CHAMFER), BASE_THICKNESS)
cavity = s3d.extrude("Interior_Cavity", s3d.rect(BASE_WIDTH - 2 * SHELL_THICKNESS, BASE_LENGTH - 2 * SHELL_THICKNESS, chamfer=EDGE_CHAMFER), BASE_THICKNESS - TOP_PLATE_THICKNESS)
s3d.cut(base, s3d.at(cavity, on=s3d.Frame((0, 0, BASE_THICKNESS - TOP_PLATE_THICKNESS), normal=(0, 0, -1))))
outer_frame = s3d.at(s3d.extrude("Outer_Hex_Frame", s3d.polygon(6, HEX_OUTER_DIA), FRAME_HEIGHT), on=base.face("top"), rz=30)
s3d.join(base, outer_frame)
opening = s3d.at(s3d.extrude("Hexagonal_Opening", s3d.polygon(6, HEX_INNER_DIA), FRAME_HEIGHT + EDGE_CHAMFER / 2), on=base.face("top").offset(-EDGE_CHAMFER / 2), rz=30)
s3d.cut(base, opening)
s3d.hole(base, CLEARANCE_HOLE_DIA, on=s3d.grid(3, 3, GRID_SPACING, GRID_SPACING))