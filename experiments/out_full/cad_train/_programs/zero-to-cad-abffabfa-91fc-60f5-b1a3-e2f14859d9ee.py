import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_HEX_FLAT = 40.0
THICKNESS = 20.0
CLEARANCE_HOLE_DIAMETER = 10.0
CLEARANCE_HOLE_OFFSET = 30.0
CHAMFER_SIZE = 1.0

part = s3d.loft("part", s3d.at(s3d.circle(OUTER_DIAMETER), z=0), s3d.at(s3d.polygon(6, INNER_HEX_FLAT), z=THICKNESS))
s3d.hole(part, CLEARANCE_HOLE_DIAMETER, on=[(0, 0), (CLEARANCE_HOLE_OFFSET, 0)])
s3d.chamfer(part, CHAMFER_SIZE, edges=["end", "hole.top"])