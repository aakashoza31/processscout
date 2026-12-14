import sand3d as s3d

OUTER_DIAMETER = 60
WALL_THICKNESS = 5
CAP_LENGTH = 30
CHAMFER_SIZE = 1
GROOVE_DEPTH = 3
GROOVE_WIDTH = 10
GROOVE_OFFSET_FROM_TOP = 12
HOLE_CLEARANCE_DIAMETER = 5
HOLE_OFFSET = 12
RIB_HEIGHT = 6
RIB_THICKNESS = 4
RIB_OFFSET = 8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cutter_extra_depth = CAP_LENGTH
cutter_depth = CAP_LENGTH + cutter_extra_depth
rib_top_width = RIB_THICKNESS - 2 * CHAMFER_SIZE
rib_top_height = RIB_HEIGHT - 2 * CHAMFER_SIZE

body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_LENGTH)
s3d.hole(body, HOLE_CLEARANCE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_OFFSET - CHAMFER_SIZE)
rib_top = s3d.extrude("Rib top", s3d.rect(rib_top_width, rib_top_height), CHAMFER_SIZE, taper=45)
rib_top = s3d.at(rib_top, z=RIB_OFFSET - CHAMFER_SIZE)
rib = s3d.join(rib, rib_top)
rib = s3d.at(rib, z=CAP_LENGTH)
body = s3d.join(body, rib)
bore = s3d.cylinder("Bore", inner_radius * 2, cutter_depth)
bore = s3d.at(bore, z=CAP_LENGTH + RIB_OFFSET - cutter_depth)
body = s3d.cut(body, bore)