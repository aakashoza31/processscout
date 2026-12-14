import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
PLATE_MARGIN = 10.0
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_DEPTH = 2.0
COUNTERSINK_ANGLE = 82.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0
TUBE_OUTER_DIAMETER = 12.0
TUBE_WALL_THICKNESS = 2.0
TUBE_LENGTH = 40.0
BEVEL_SIZE = 1.0
EMBED_DEPTH = 1.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * PLATE_MARGIN, PLATE_WIDTH - 2 * PLATE_MARGIN).turn(rx=180).move(z=0), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
ribs = s3d.at(s3d.box("Underside ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 3, RIB_SPACING, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(plate, ribs)

def radial_tube(x, y, rx, ry):
    outer = s3d.cylinder("Tube outer", TUBE_OUTER_DIAMETER, TUBE_LENGTH - BEVEL_SIZE)
    end = s3d.at(s3d.cone("Tube bevel", TUBE_OUTER_DIAMETER, BEVEL_SIZE, TUBE_OUTER_DIAMETER - 2 * BEVEL_SIZE), z=TUBE_LENGTH - BEVEL_SIZE)
    s3d.join(outer, end)
    s3d.hole(outer, TUBE_OUTER_DIAMETER - 2 * TUBE_WALL_THICKNESS)
    return s3d.at(outer, x=x, y=y, z=PLATE_THICKNESS - EMBED_DEPTH, rx=rx, ry=ry)

s3d.join(plate, radial_tube(PLATE_LENGTH / 2, 0, 0, 90), radial_tube(-PLATE_LENGTH / 2, 0, 0, -90), radial_tube(0, PLATE_WIDTH / 2, -90, 0), radial_tube(0, -PLATE_WIDTH / 2, 90, 0))