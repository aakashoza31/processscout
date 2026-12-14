import sand3d as s3d

OUTER_DIA = 80
INNER_DIA = 40
CAP_THICKNESS = 10
FILLET_RADIUS = 3
LATTICE_PITCH = 12
LATTICE_GAP = 6
LATTICE_ROWS = 5
LATTICE_COLS = 5
BOSS_DIA = 10
BOSS_HEIGHT = 3

cap = s3d.cylinder("Cap", OUTER_DIA, CAP_THICKNESS)
s3d.fillet(cap, FILLET_RADIUS, edges="top bottom")
s3d.hole(cap, INNER_DIA, depth=CAP_THICKNESS)
cutters = s3d.extrude("Lattice cutter", s3d.rect(LATTICE_GAP, LATTICE_GAP), CAP_THICKNESS)
s3d.cut(cap, s3d.at(cutters, on=s3d.grid(LATTICE_COLS, LATTICE_ROWS, LATTICE_PITCH, LATTICE_PITCH)))
boss = s3d.at(s3d.cylinder("Mounting boss", BOSS_DIA, BOSS_HEIGHT), z=CAP_THICKNESS)
s3d.join(cap, boss)