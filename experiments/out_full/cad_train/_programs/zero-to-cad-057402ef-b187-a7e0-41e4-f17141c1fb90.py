import sand3d as s3d
COVER_LENGTH = 80
COVER_WIDTH = 60
COVER_THICKNESS = 5
WALL_THICKNESS = 2
BOSS_DIAMETER = 30
BOSS_HEIGHT = 8
FIN_COUNT = 6
FIN_THICKNESS = 2
FIN_HEIGHT = 10
TAB_WIDTH = 12
TAB_HEIGHT = 8
EDGE_CHAMFER = 0.2

fin_spacing = (COVER_WIDTH - 2 * WALL_THICKNESS - FIN_COUNT * FIN_THICKNESS) / (FIN_COUNT + 1)
fin_pitch = fin_spacing + FIN_THICKNESS
plate = s3d.at(s3d.box("cover", COVER_LENGTH, COVER_WIDTH, COVER_THICKNESS), x=-2.5, z=1.5)
fins = s3d.at(s3d.box("fin", COVER_LENGTH - 2 * WALL_THICKNESS, FIN_THICKNESS, FIN_HEIGHT), x=-2.5, z=COVER_THICKNESS + 1.5, on=s3d.grid(1, FIN_COUNT, 0, fin_pitch).move(y=-0.857))
s3d.join(plate, fins)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-2.5, z=COVER_THICKNESS + 1.5)
s3d.join(plate, boss)
tab = s3d.at(s3d.box("tab", COVER_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=COVER_LENGTH / 2, z=4)
s3d.join(plate, tab)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")