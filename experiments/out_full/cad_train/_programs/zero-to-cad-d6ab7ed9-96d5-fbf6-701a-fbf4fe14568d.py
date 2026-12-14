import sand3d as s3d
LENGTH = 80.0
START_SIZE = 50.0
END_DIAMETER = 30.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 20.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
outer = s3d.loft("Outer", s3d.at(s3d.rect(START_SIZE, START_SIZE), z=0), s3d.at(s3d.circle(END_DIAMETER), z=LENGTH))
inner = s3d.loft("Cavity", s3d.at(s3d.rect(START_SIZE - 2 * WALL_THICKNESS, START_SIZE - 2 * WALL_THICKNESS), z=0), s3d.at(s3d.circle(END_DIAMETER - 2 * WALL_THICKNESS), z=LENGTH))
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, LENGTH)
s3d.join(outer, rib)
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(outer, CHAMFER_DIST, angle=45)