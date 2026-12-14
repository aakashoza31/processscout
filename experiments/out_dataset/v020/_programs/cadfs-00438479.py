import sand3d as s3d

PLATE_WIDTH = 58.24
PLATE_DEPTH = 70.37
PLATE_LEFT_DEPTH = 48.51
PLATE_CORNER_X = 35.86
PLATE_RIGHT_CUT = 24.59
PLATE_THICKNESS = 2.0
WALL_WIDTH = 48.52
WALL_HEIGHT = 22.0
WALL_THICKNESS = PLATE_THICKNESS
BASE_HOLE_RADIUS = 2.0
SLOT_RADIUS = 3.5
SLOT_BOTTOM_CENTER = 7.5
SLOT_TOP_CENTER = 14.5

# Sketch-dimensioned mounting-hole centres (x, y), rounded to 0.01 mm.
BASE_HOLE_CENTRES = [(33.98, 58.10), (46.47, 37.60), (13.48, 45.60), (25.97, 25.11)]
# The two dimensioned slot-column coordinates, rounded to 0.01 mm.
SLOT_X_POSITIONS = [7.17, 39.17]
# Pentagonal plate outline points, calculated from the named source dimensions.
PLATE_OUTLINE = [(-PLATE_WIDTH/2, -PLATE_DEPTH/2), (PLATE_WIDTH/2, -PLATE_DEPTH/2), (PLATE_WIDTH/2, PLATE_WIDTH-PLATE_RIGHT_CUT-PLATE_DEPTH/2), (PLATE_CORNER_X-PLATE_WIDTH/2, PLATE_DEPTH/2), (-PLATE_WIDTH/2, PLATE_LEFT_DEPTH-PLATE_DEPTH/2)]
plate = s3d.extrude("Bracket", s3d.poly(PLATE_OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, 2 * BASE_HOLE_RADIUS, on=[(x-PLATE_WIDTH/2, y-PLATE_DEPTH/2) for x, y in BASE_HOLE_CENTRES])
wall = s3d.at(s3d.box("RearWall", WALL_WIDTH, WALL_THICKNESS, WALL_HEIGHT), x=WALL_WIDTH/2-PLATE_WIDTH/2, y=WALL_THICKNESS/2-PLATE_DEPTH/2)
face = wall.face("+Y")
slot_ends = [face.move(x=WALL_WIDTH/2-x, y=z) for x in SLOT_X_POSITIONS for z in (SLOT_BOTTOM_CENTER, SLOT_TOP_CENTER)]
s3d.hole(wall, 2*SLOT_RADIUS, on=slot_ends)
s3d.pocket(wall, s3d.slot(SLOT_TOP_CENTER-SLOT_BOTTOM_CENTER+2*SLOT_RADIUS, 2*SLOT_RADIUS), depth=WALL_THICKNESS, on=[face.move(x=WALL_WIDTH/2-x, y=(SLOT_BOTTOM_CENTER+SLOT_TOP_CENTER)/2).turn(rz=90) for x in SLOT_X_POSITIONS])
s3d.join(plate, wall)