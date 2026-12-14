import sand3d as s3d

OUTER_DIAMETER = 40.0
SLEEVE_LENGTH = 25.0
WALL_THICKNESS = 2.0
GROOVE_DEPTH = 0.8
BEVEL_AMOUNT = 1.5
BASE_PLATE_WIDTH = 50.0
BASE_PLATE_HEIGHT = 20.0
BASE_PLATE_THICKNESS = 5.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_SPACING = 30.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_radius = outer_radius - WALL_THICKNESS / 2
bevel_start_z = SLEEVE_LENGTH - BEVEL_AMOUNT
sleeve_base = BASE_PLATE_THICKNESS

sleeve = s3d.at(s3d.cylinder("sleeve", OUTER_DIAMETER, bevel_start_z), z=sleeve_base)
bevel = s3d.at(s3d.cone("sleeve bevel", OUTER_DIAMETER, BEVEL_AMOUNT, d2=OUTER_DIAMETER - 2 * BEVEL_AMOUNT), z=sleeve_base + bevel_start_z)
s3d.join(sleeve, bevel)
plate = s3d.box("base plate", BASE_PLATE_WIDTH, BASE_PLATE_HEIGHT, BASE_PLATE_THICKNESS)
s3d.join(sleeve, plate)
s3d.cut(sleeve, s3d.at(s3d.cylinder("interior", 2 * inner_radius, SLEEVE_LENGTH - 2 * WALL_THICKNESS), z=sleeve_base + WALL_THICKNESS))
s3d.cut(sleeve, s3d.at(s3d.cylinder("top recess", 2 * groove_radius, GROOVE_DEPTH + WALL_THICKNESS), z=sleeve_base + SLEEVE_LENGTH - GROOVE_DEPTH))
s3d.hole(sleeve, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING).move(z=sleeve_base), depth=SLEEVE_LENGTH + BASE_PLATE_THICKNESS + 2 * WALL_THICKNESS)