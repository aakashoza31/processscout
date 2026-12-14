import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FIN_HEIGHT = 30.0
FIN_THICKNESS = 3.0
FIN_SPACING = 6.0
TOTAL_FINS = 8
SPLIT_GAP = 2.0
VENT_DIAMETER = 20.0
CHAMFER_EDGE = 0.5

HALF_FINS = TOTAL_FINS // 2
FIN_PITCH = FIN_THICKNESS + FIN_SPACING
base = s3d.box("Heat sink", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
fin = s3d.box("Fin", FIN_THICKNESS, BASE_WIDTH, FIN_HEIGHT + BASE_THICKNESS)
fins = s3d.at(fin, on=[s3d.Frame((-41.5, 0, 0)), s3d.Frame((-32.5, 0, 0)), s3d.Frame((-23.5, 0, 0)), s3d.Frame((-14.5, 0, 0)), s3d.Frame((14.5, 0, 0)), s3d.Frame((23.5, 0, 0)), s3d.Frame((32.5, 0, 0)), s3d.Frame((41.5, 0, 0))])
s3d.join(base, fins)
s3d.hole(base, VENT_DIAMETER)
s3d.chamfer(base, CHAMFER_EDGE, edges="side")