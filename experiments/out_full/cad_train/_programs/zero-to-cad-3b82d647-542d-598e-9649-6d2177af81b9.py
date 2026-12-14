import sand3d as s3d

ARM_LENGTH = 80.0
START_WIDTH = 20.0
END_WIDTH = 30.0
THICKNESS = 10.0
OFFSET_Y = 5.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 15.0
HOLE_OFFSET_X = 5.0

inner_start_width = START_WIDTH - 2 * WALL_THICKNESS
inner_end_width = END_WIDTH - 2 * WALL_THICKNESS
inner_thickness = THICKNESS - 2 * WALL_THICKNESS
outer = s3d.loft("LeverOuter", s3d.at(s3d.rect(START_WIDTH, THICKNESS), y=0), s3d.at(s3d.rect(END_WIDTH, THICKNESS), z=ARM_LENGTH, y=OFFSET_Y))
inner = s3d.loft("LeverCavity", s3d.at(s3d.rect(inner_start_width, inner_thickness), z=WALL_THICKNESS), s3d.at(s3d.rect(inner_end_width, inner_thickness), z=ARM_LENGTH-WALL_THICKNESS, y=OFFSET_Y))
outer = s3d.cut(outer, inner)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, ARM_LENGTH), z=0)
outer = s3d.join(outer, rib)
s3d.hole(outer, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((HOLE_OFFSET_X, OFFSET_Y, ARM_LENGTH)))