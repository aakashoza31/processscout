import sand3d as s3d

LENGTH_LEG = 60.0
WIDTH_LEG = 15.0
THICKNESS = 8.0
CHAMFER_DIST = 3.0
INSERT_DIAMETER = 5.5
INSERT_DEPTH = THICKNESS
LATTICE_SPACING = 8.0
LATTICE_THICKNESS = 2.0
LATTICE_OFFSET = 4.0

brace = s3d.box("Brace", LENGTH_LEG, WIDTH_LEG, THICKNESS)
leg_y = s3d.box("Leg Y", WIDTH_LEG, LENGTH_LEG, THICKNESS)
s3d.join(brace, leg_y)
s3d.chamfer(brace, CHAMFER_DIST)
cavity = s3d.box("Cavity", WIDTH_LEG, WIDTH_LEG, THICKNESS * 2)
s3d.cut(brace, cavity)
s3d.hole(brace, INSERT_DIAMETER, on=(WIDTH_LEG/2, WIDTH_LEG/2), depth=INSERT_DEPTH)

rib_count = int((WIDTH_LEG - 2 * LATTICE_OFFSET) // LATTICE_SPACING) + 1
for i in range(rib_count):
    position = LATTICE_OFFSET + i * LATTICE_SPACING
    horizontal = s3d.at(s3d.box("Horizontal rib", WIDTH_LEG, LATTICE_THICKNESS, THICKNESS), x=WIDTH_LEG/2, y=position)
    vertical = s3d.at(s3d.box("Vertical rib", LATTICE_THICKNESS, WIDTH_LEG, THICKNESS), x=position, y=WIDTH_LEG/2)
    s3d.join(brace, horizontal, vertical)