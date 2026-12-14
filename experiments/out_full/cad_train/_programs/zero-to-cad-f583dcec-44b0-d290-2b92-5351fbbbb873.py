import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 5.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 8.0
BEVEL = 1.0
HOLE_DIA = 5.0
HOLE_OFFSET = 12.0

base = s3d.extrude("tray", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
rim_height = RIB_HEIGHT + 1.0
side = s3d.at(s3d.extrude("side ribs", s3d.rect(RIB_WIDTH, BASE_WIDTH + 2 * RIB_WIDTH), rim_height), x=BASE_LENGTH / 2 + RIB_WIDTH / 2, z=BASE_THICKNESS - 1.0)
side_copy = s3d.transform(s3d.copy(side), mirror="x")
ends = s3d.at(s3d.extrude("end ribs", s3d.rect(BASE_LENGTH, RIB_WIDTH), rim_height), y=BASE_WIDTH / 2 + RIB_WIDTH / 2, z=BASE_THICKNESS - 1.0)
end_copy = s3d.transform(s3d.copy(ends), mirror="y")
base = s3d.join(base, side, side_copy, ends, end_copy)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, BASE_LENGTH - 2 * HOLE_OFFSET, BASE_WIDTH - 2 * HOLE_OFFSET))
s3d.chamfer(base, BEVEL, edges="side", angle=30)
