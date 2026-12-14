import sand3d as s3d
BASE_LENGTH = 100.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
NUM_FINS = 8
FIN_THICKNESS = 2.0
FIN_HEIGHT = 15.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 3.0

fin_spacing = (BASE_WIDTH - NUM_FINS * FIN_THICKNESS) / (NUM_FINS + 1)
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
fins = [s3d.at(s3d.box("fin", BASE_LENGTH, FIN_THICKNESS, FIN_HEIGHT), y=-BASE_WIDTH / 2 + fin_spacing + FIN_THICKNESS / 2 + i * (FIN_THICKNESS + fin_spacing), z=BASE_THICKNESS) for i in range(NUM_FINS)]
s3d.join(base, fins)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, BOSS_DIAMETER / 2 + 5.0))