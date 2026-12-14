import sand3d as s3d

TRAY_LENGTH = 80
TRAY_WIDTH = 50
TRAY_HEIGHT = 15
WALL_THICKNESS = 2
RIB_HEIGHT = 5
RIB_WIDTH = 10
HOLE_DIAMETER = 5
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 15
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
CHAMFER_DISTANCE = 1
OVERLAP = 0.6

tray = s3d.extrude("tray", s3d.rect(TRAY_LENGTH, TRAY_WIDTH, chamfer=CHAMFER_DISTANCE), TRAY_HEIGHT)
inner_length = TRAY_LENGTH - 2 * WALL_THICKNESS
inner_width = TRAY_WIDTH - 2 * WALL_THICKNESS
inner_height = TRAY_HEIGHT - WALL_THICKNESS
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(inner_length, inner_width, chamfer=CHAMFER_DISTANCE), inner_height), z=WALL_THICKNESS)
s3d.cut(tray, cavity)
s3d.hole(tray, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))
rib_bottom = WALL_THICKNESS - OVERLAP
rib_height = RIB_HEIGHT + OVERLAP
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, tray_width := TRAY_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_DISTANCE), rib_height), z=rib_bottom)
s3d.join(tray, rib)