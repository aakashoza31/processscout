import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 4.0
EDGE_RADIUS = 0.8
CHAMFER_DISTANCE = 0.4
LATTICE_SPACING = 10.0
LATTICE_WALL = 1.0
SCREW_HOLE_OFFSET = 18.0
SCREW_HOLE_DIAMETER = 3.0
SCREW_HOLE_CBORE_DIAMETER = 5.5
SCREW_HOLE_CBORE_DEPTH = 2.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 6.0
TAB_THICKNESS = 2.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
# Side openings: each rectangular cutter reaches beyond both plate faces.
side_cut_x = s3d.box("Side recess X", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT + PLATE_THICKNESS)
side_cut_y = s3d.box("Side recess Y", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT + PLATE_THICKNESS)
side_cut_x = s3d.at(side_cut_x, x=PLATE_WIDTH / 2 - TAB_WIDTH / 2)
side_cut_y = s3d.at(side_cut_y, y=PLATE_DEPTH / 2 - TAB_WIDTH / 2)
side_cut_x_other = s3d.transform(s3d.copy(side_cut_x), mirror="x")
side_cut_y_other = s3d.transform(s3d.copy(side_cut_y), mirror="y")
s3d.cut(plate, side_cut_x, side_cut_x_other, side_cut_y, side_cut_y_other)
# Four screw positions are measured from the lower-left XY corner in the source.
screw_frames = s3d.grid(2, 2, PLATE_WIDTH - 2 * SCREW_HOLE_OFFSET, PLATE_DEPTH - 2 * SCREW_HOLE_OFFSET)
screw_frames = [f.move(x=SCREW_HOLE_OFFSET - PLATE_WIDTH / 2, y=SCREW_HOLE_OFFSET - PLATE_DEPTH / 2) for f in screw_frames]
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=screw_frames)
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=screw_frames, cbore=(SCREW_HOLE_CBORE_DIAMETER, SCREW_HOLE_CBORE_DEPTH))
opening = LATTICE_SPACING - 2 * LATTICE_WALL
lattice_frames = s3d.grid(8, 8, LATTICE_SPACING, LATTICE_SPACING)
lattice_tool = s3d.box("Lattice cutter", opening, opening, PLATE_THICKNESS + 0.1)
s3d.cut(plate, s3d.at(lattice_tool, on=lattice_frames))