import sand3d as s3d
PLATE_SIZE = 80
PLATE_THICKNESS = 5
RIB_WIDTH = 5
RECESSED_SIZE = 40
RECESSED_DEPTH = 2
RIB_HEIGHT = 1
CHAMFER_SIZE = 2
MOUNTING_HOLE_DIA = 10
MOUNTING_HOLE_OFFSET = 20

base = s3d.box("Base", PLATE_SIZE, PLATE_SIZE, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE)
outer_size = RECESSED_SIZE + 2 * RIB_WIDTH
rib_outer_height = PLATE_THICKNESS + RIB_HEIGHT
outer = s3d.box("Outer frame", outer_size, outer_size, rib_outer_height)
s3d.chamfer(outer, CHAMFER_SIZE)
s3d.join(base, outer)
cavity = s3d.box("Cavity tool", RECESSED_SIZE, RECESSED_SIZE, rib_outer_height + 2 * CHAMFER_SIZE + PLATE_THICKNESS)
s3d.at(cavity, z=rib_outer_height / 2 - (rib_outer_height + 2 * CHAMFER_SIZE + PLATE_THICKNESS) / 2)
s3d.cut(base, cavity)
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNTING_HOLE_OFFSET, 2 * MOUNTING_HOLE_OFFSET))