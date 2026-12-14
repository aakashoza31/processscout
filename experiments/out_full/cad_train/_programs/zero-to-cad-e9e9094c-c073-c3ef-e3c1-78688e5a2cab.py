import sand3d as s3d
PULLEY_OUTER_DIA = 80
PULLEY_WIDTH = 30
HUB_DIA = 30
HUB_DEPTH = 10
WALL_THICKNESS = 5
SPLIT_GAP_WIDTH = 2
CENTRAL_HOLE_DIA = 12
CHAMFER_SIZE = 1
KEYSEAT_WIDTH = 6
KEYSEAT_DEPTH = 8
pulley = s3d.cylinder("Pulley", PULLEY_OUTER_DIA, PULLEY_WIDTH)
cavity = s3d.at(s3d.cylinder("Cavity", PULLEY_OUTER_DIA - 2 * WALL_THICKNESS, PULLEY_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(pulley, cavity)
s3d.hole(pulley, CENTRAL_HOLE_DIA)
keyseat = s3d.at(s3d.box("Keyseat", KEYSEAT_WIDTH, KEYSEAT_DEPTH, PULLEY_WIDTH + 2 * WALL_THICKNESS), x=HUB_DIA / 2 - KEYSEAT_WIDTH / 2, z=PULLEY_WIDTH / 2)
s3d.cut(pulley, keyseat)
split = s3d.at(s3d.box("Split", PULLEY_OUTER_DIA + 10, SPLIT_GAP_WIDTH, PULLEY_WIDTH + 10), z=-(PULLEY_WIDTH + 10) / 2)
s3d.cut(pulley, split)
s3d.chamfer(pulley, CHAMFER_SIZE, angle=30, edges="top")