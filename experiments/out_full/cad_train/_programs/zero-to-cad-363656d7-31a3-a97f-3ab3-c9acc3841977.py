import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 2.0
OR_GROOVE_DIA = 30.0
OR_GROOVE_CROSS_SECTION = 2.0
OR_GROOVE_DEPTH = 1.0
CHAMFER_SIZE = 0.5
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.grid(2, 2, PLATE_LENGTH / 2, PLATE_WIDTH / 2).turn(rx=180))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
outer_radius = OR_GROOVE_DIA / 2
inner_radius = outer_radius - OR_GROOVE_CROSS_SECTION
outer = s3d.at(s3d.cylinder("Groove", OR_GROOVE_DIA, OR_GROOVE_DEPTH), z=PLATE_THICKNESS + RIB_HEIGHT - OR_GROOVE_DEPTH)
inner = s3d.at(s3d.cylinder("GrooveCore", 2 * inner_radius, OR_GROOVE_DEPTH), z=PLATE_THICKNESS + RIB_HEIGHT - OR_GROOVE_DEPTH)
s3d.cut(outer, inner)
s3d.cut(plate, outer)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
