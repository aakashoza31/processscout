import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
WALL_THICKNESS = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
CORNER_RADIUS = 6.0
CHAMFER_DIST = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 25.0
HOLE_OFFSET_Y = 20.0
INTERSECT_DEPTH = 0.2
CUTTER_EXTRA = WALL_THICKNESS
RING_INNER_DEPTH = RIB_HEIGHT + INTERSECT_DEPTH

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), WALL_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
s3d.chamfer(plate, CHAMFER_DIST, edges="bottom")
ring_height = RIB_HEIGHT + INTERSECT_DEPTH
outer_rib = s3d.extrude("OuterRib", s3d.rect(PLATE_LENGTH + 2 * RIB_WIDTH, PLATE_WIDTH + 2 * RIB_WIDTH), ring_height)
inner_cutter = s3d.at(s3d.extrude("InnerRibCutter", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), ring_height + CUTTER_EXTRA), z=-CUTTER_EXTRA / 2)
s3d.cut(outer_rib, inner_cutter)
s3d.at(outer_rib, z=WALL_THICKNESS - INTERSECT_DEPTH)
s3d.join(plate, outer_rib)
