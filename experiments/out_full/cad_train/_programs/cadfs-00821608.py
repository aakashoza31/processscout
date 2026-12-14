import sand3d as s3d

HALF_SIDE = 114.3
SIDE = 2 * HALF_SIDE
HALF_HOLE = 12.7
HOLE_SIDE = 2 * HALF_HOLE

part = s3d.box("Part", SIDE, SIDE, SIDE)
cut_x = s3d.box("x opening", SIDE, HOLE_SIDE, HOLE_SIDE)
cut_y = s3d.box("y opening", HOLE_SIDE, SIDE, HOLE_SIDE)
cut_z = s3d.box("z opening", HOLE_SIDE, HOLE_SIDE, SIDE)
s3d.cut(part, cut_x, cut_y, cut_z)