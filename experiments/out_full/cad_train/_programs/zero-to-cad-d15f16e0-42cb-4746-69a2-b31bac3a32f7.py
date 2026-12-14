import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 5.0
FIN_HEIGHT = 60.0
FIN_SPACING = 10.0
FIN_WIDTH_START = 6.0
FIN_WIDTH_END = 4.0
FIN_COUNT_X = 5
FIN_COUNT_Y = 5
FIN_DEPTH = 6.0
CHAMFER_DISTANCE = 1.0

base = s3d.box("HeatSink", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
fin = s3d.extrude("fin", s3d.rect(FIN_WIDTH_START, FIN_DEPTH), FIN_HEIGHT, taper=math.degrees(math.atan((FIN_WIDTH_START - FIN_WIDTH_END) / (2 * FIN_HEIGHT))))
fin = s3d.at(fin, z=BASE_THICKNESS)
fins = s3d.at(fin, on=s3d.grid(FIN_COUNT_X, FIN_COUNT_Y, (BASE_WIDTH - 2 * FIN_SPACING) / (FIN_COUNT_X - 1), (BASE_LENGTH - 2 * FIN_SPACING) / (FIN_COUNT_Y - 1)))
s3d.join(base, fins)
s3d.chamfer(base, CHAMFER_DISTANCE)