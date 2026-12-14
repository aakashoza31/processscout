import sand3d as s3d

ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
SHELF_DEPTH = 12.0
SHELF_HEIGHT = 5.0
SHELF_MARGIN = WALL_THICKNESS * 2
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
CHAMFER_DISTANCE = 0.5

inner_length = ENCLOSURE_LENGTH - 2 * WALL_THICKNESS
inner_width = ENCLOSURE_WIDTH - 2 * WALL_THICKNESS
shelf_length = inner_length - 2 * SHELF_MARGIN
inner_cavity_height = ENCLOSURE_HEIGHT - WALL_THICKNESS

outer = s3d.box("Enclosure", ENCLOSURE_LENGTH, ENCLOSURE_WIDTH, ENCLOSURE_HEIGHT)
s3d.pocket(outer, s3d.rect(inner_length, inner_width), depth=inner_cavity_height, on=outer.face("top"))
shelf = s3d.at(s3d.box("Shelf", shelf_length, SHELF_DEPTH, SHELF_HEIGHT), y=-ENCLOSURE_WIDTH / 2 + SHELF_DEPTH / 2, z=WALL_THICKNESS + SHELF_HEIGHT / 2)
s3d.join(outer, shelf)
holes = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=ENCLOSURE_HEIGHT / 2)
s3d.hole(outer, HOLE_DIAMETER, on=holes, depth=ENCLOSURE_WIDTH)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="side")