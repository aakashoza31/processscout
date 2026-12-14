import sand3d as s3d

ROD_LENGTH = 80.0
ROD_DIA = 30.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 4.0
GROOVE_START = 20.0
CHUTE_LEN = 20.0
CHUTE_W = 12.0
CHUTE_H = 6.0
CHUTE_ANGLE = 30.0
CHAMFER_DIST = 0.5
HOLE_DIA = 3.0
HOLE_COUNT = 6

rod = s3d.cylinder("Rod", ROD_DIA, ROD_LENGTH)
groove = s3d.at(s3d.box("Groove cutter", GROOVE_DEPTH, GROOVE_WIDTH, ROD_LENGTH + 2 * WALL_THICKNESS), x=ROD_DIA / 2 - GROOVE_DEPTH / 2, z=-WALL_THICKNESS)
s3d.cut(rod, groove)
rib_width = (ROD_DIA - 2 * WALL_THICKNESS) * 0.4
rib_length = ROD_LENGTH - 15.0
rib_offset = (ROD_DIA - 2 * WALL_THICKNESS) / 2 - rib_width / 2
rib = s3d.at(s3d.box("Internal rib", rib_width, WALL_THICKNESS, rib_length), x=rib_offset, z=(ROD_LENGTH - rib_length) / 2)
s3d.join(rod, rib)
s3d.hole(rod, HOLE_DIA, on=s3d.ring(HOLE_COUNT, ROD_DIA / 2 - WALL_THICKNESS - 1.0, angle=360.0 / (HOLE_COUNT - 1)))
chute = s3d.box("Chute", CHUTE_LEN, CHUTE_W, CHUTE_H)
s3d.chamfer(chute, CHAMFER_DIST)
chute = s3d.transform(chute, z=ROD_LENGTH - CHUTE_H / 2, ry=CHUTE_ANGLE)
s3d.join(rod, chute)