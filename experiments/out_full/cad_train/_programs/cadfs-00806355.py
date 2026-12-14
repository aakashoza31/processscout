import sand3d as s3d

OUTER_DIAMETER = 6.35
INNER_DIAMETER = 4.7625
SLEEVE_DEPTH = 12.7
ROD_DEPTH = 146.05
EXTRUSION_OFFSET = 25.4
HOLE_RADIUS = 0.794
HOLE_DEPTH = 6.35
HOLE_POSITION = 142.5194

rod = s3d.at(s3d.cylinder("rod", INNER_DIAMETER, ROD_DEPTH), z=EXTRUSION_OFFSET)
sleeve = s3d.at(s3d.tube("sleeve", OUTER_DIAMETER, INNER_DIAMETER, SLEEVE_DEPTH), z=EXTRUSION_OFFSET)
s3d.join(rod, sleeve)
cross_hole = s3d.cylinder("cross hole tool", 2 * HOLE_RADIUS, HOLE_DEPTH)
cross_hole = s3d.at(cross_hole, on=s3d.Frame((0, 0, EXTRUSION_OFFSET + HOLE_POSITION), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.cut(rod, cross_hole)