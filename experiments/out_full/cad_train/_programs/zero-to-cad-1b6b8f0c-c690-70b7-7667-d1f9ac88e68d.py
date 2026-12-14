import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 12.0
WALL_THICKNESS = 2.0
EDGE_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0

plate = s3d.extrude("WallAnchorPlate", s3d.poly([(-40, -35), (40, -35), (40, 25), (10, 25), (10, 35), (-10, 35), (-10, 25), (-40, 25)], fillet=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
cavity = s3d.box("Cavity", PLATE_WIDTH - 2 * WALL_THICKNESS, PLATE_HEIGHT - 2 * WALL_THICKNESS, PLATE_THICKNESS - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, y=-5, z=WALL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=-5))