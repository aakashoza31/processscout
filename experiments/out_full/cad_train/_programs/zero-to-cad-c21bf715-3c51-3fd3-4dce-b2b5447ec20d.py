import sand3d as s3d

ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 20.0
RIB_OFFSET_FROM_BOTTOM = 5.0
STANDOFF_HOLE_DIAMETER = 3.0
STANDOFF_HOLE_DEPTH = ENCLOSURE_HEIGHT - WALL_THICKNESS
STANDOFF_OFFSET_X = 10.0
STANDOFF_OFFSET_Y = 10.0
CHAMFER_SIZE = 0.5

rib_center_z = RIB_OFFSET_FROM_BOTTOM + RIB_HEIGHT / 2
rib_depth = WALL_THICKNESS
cavity_length = ENCLOSURE_LENGTH - 2 * WALL_THICKNESS
cavity_width = ENCLOSURE_WIDTH - 2 * WALL_THICKNESS
cavity_height = ENCLOSURE_HEIGHT - WALL_THICKNESS
cutter_extra_depth = WALL_THICKNESS
hole_x = ENCLOSURE_LENGTH / 2 - STANDOFF_OFFSET_X
hole_y = ENCLOSURE_WIDTH / 2 - STANDOFF_OFFSET_Y

outer = s3d.box("Enclosure", ENCLOSURE_LENGTH, ENCLOSURE_WIDTH, ENCLOSURE_HEIGHT)
s3d.pocket(outer, s3d.rect(cavity_length, cavity_width), depth=cavity_height, on=outer.face("top"))
rib = s3d.at(s3d.box("Back rib", RIB_WIDTH, rib_depth, RIB_HEIGHT), y=-ENCLOSURE_WIDTH / 2 - rib_depth / 2, z=rib_center_z)
s3d.join(outer, rib)
s3d.hole(outer, STANDOFF_HOLE_DIAMETER, depth=STANDOFF_HOLE_DEPTH, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)