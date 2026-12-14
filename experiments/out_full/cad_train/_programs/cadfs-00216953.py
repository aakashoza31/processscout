import sand3d as s3d
RAIL_HEIGHT = 38.1
EXTRUDE_DEPTH = 19.05
GAP = 38.1
SECTION_LENGTH = 203.2
LEFT_END = -1314.51
RIGHT_END = 1123.89
PLATE_LENGTH = RIGHT_END - LEFT_END
MID_X = (LEFT_END + RIGHT_END) / 2

section = s3d.box("rail section", SECTION_LENGTH, RAIL_HEIGHT, EXTRUDE_DEPTH)
first = s3d.at(section, x=LEFT_END + SECTION_LENGTH / 2 - MID_X, z=RAIL_HEIGHT + EXTRUDE_DEPTH / 2)
regular = s3d.at(s3d.copy(section), x=-800.16 + SECTION_LENGTH / 2 - MID_X, z=RAIL_HEIGHT + EXTRUDE_DEPTH / 2)
regular = s3d.at(regular, on=s3d.grid(7, 1, 241.3))
rail = s3d.join(first, regular)
plate = s3d.box("vertical plate", PLATE_LENGTH, EXTRUDE_DEPTH, RAIL_HEIGHT)
plate = s3d.at(plate, x=0, y=RAIL_HEIGHT / 2 - EXTRUDE_DEPTH / 2, z=EXTRUDE_DEPTH)
rail = s3d.join(rail, plate)
