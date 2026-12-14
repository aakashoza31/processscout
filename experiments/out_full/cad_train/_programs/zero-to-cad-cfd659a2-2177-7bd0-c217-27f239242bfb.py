import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 2.0
FIN_WIDTH = 8.0
FIN_THICKNESS = 3.0
FIN_HEIGHT = 20.0
FIN_SPACING = 6.0
FIN_OFFSET = 10.0
CHAMFER_SIZE = 1.0
SCREW_HOLE_DIAMETER = 2.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
plate = s3d.join(plate, boss)
fin = s3d.box("Fin", FIN_WIDTH, FIN_THICKNESS, FIN_HEIGHT)
first_fin_x = -PLATE_WIDTH / 2 + FIN_OFFSET + FIN_WIDTH / 2
fins = s3d.at(fin, on=s3d.grid(4, 1, FIN_WIDTH + FIN_SPACING).move(x=first_fin_x + 1.5 * (FIN_WIDTH + FIN_SPACING)), z=0)
plate = s3d.join(plate, fins)
s3d.hole(plate, SCREW_HOLE_DIAMETER, on=[(-30.0, -30.0), (-30.0, 30.0), (30.0, -30.0), (30.0, 30.0)])