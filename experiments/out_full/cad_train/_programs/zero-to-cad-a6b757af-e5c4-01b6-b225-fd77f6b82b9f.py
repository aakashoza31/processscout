import sand3d as s3d
OVERALL_WIDTH = 100.0
OVERALL_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
FLANGE_THICKNESS = 3.0
FLANGE_DEPTH = 2.0
CELL_DIA = 8.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING_X = 70.0
MOUNT_HOLE_SPACING_Y = 50.0
CHAMFER_DIST = 0.5

inner_w = OVERALL_WIDTH - 2 * FLANGE_THICKNESS
inner_h = OVERALL_HEIGHT - 2 * FLANGE_THICKNESS
cell_side = CELL_DIA / 1.73
hex_dia = cell_side

plate = s3d.box("Perforated plate", OVERALL_WIDTH, OVERALL_HEIGHT, PLATE_THICKNESS)
# Recess the inner field from the top, preserving a raised perimeter.
pocket_tool = s3d.box("recess tool", inner_w, inner_h, FLANGE_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=PLATE_THICKNESS-FLANGE_DEPTH)
plate = s3d.cut(plate, pocket_tool)
# Perforation field on an offset hexagonal lattice.
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, hex_dia), PLATE_THICKNESS)
hex_frames = s3d.grid(12, 10, CELL_DIA, CELL_DIA * 0.866, stagger=True).move(x=-inner_w/2, y=-inner_h/2)
plate = s3d.cut(plate, s3d.at(hex_tool, on=hex_frames))
# Four mounting holes.
mount_frames = s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y)
plate = s3d.hole(plate, MOUNT_HOLE_DIA, on=mount_frames)
s3d.chamfer(plate, CHAMFER_DIST)