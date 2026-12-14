import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FIN_HEIGHT = 20.0
FIN_THICKNESS = 2.0
FIN_SPACING = 8.0
FIN_COUNT = 5
SENSOR_CAVITY_LENGTH = 20.0
SENSOR_CAVITY_WIDTH = 10.0
SENSOR_CAVITY_DEPTH = 4.0
SENSOR_CAVITY_OFFSET_X = 0.0
SENSOR_CAVITY_OFFSET_Y = 0.0
HOLE_DIAMETER = 3.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
fin_pitch = FIN_THICKNESS + FIN_SPACING
fins = []
for x in [-2 * fin_pitch, -fin_pitch, 0, fin_pitch, 2 * fin_pitch]:
    fin = s3d.box("fin", FIN_THICKNESS, FIN_HEIGHT, FIN_HEIGHT)
    fin = s3d.transform(fin, x=x, y=0, z=BASE_THICKNESS)
    s3d.fillet(fin, FILLET_RADIUS, edges="side")
    fins.append(fin)
s3d.join(base, fins)
pocket = s3d.at(s3d.extrude("sensor cavity", s3d.rect(SENSOR_CAVITY_LENGTH, SENSOR_CAVITY_WIDTH), SENSOR_CAVITY_DEPTH), x=SENSOR_CAVITY_OFFSET_X, y=SENSOR_CAVITY_OFFSET_Y, z=BASE_THICKNESS + FIN_HEIGHT - SENSOR_CAVITY_DEPTH)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))