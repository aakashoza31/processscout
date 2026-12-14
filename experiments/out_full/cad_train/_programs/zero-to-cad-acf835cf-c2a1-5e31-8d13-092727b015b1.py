import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 10.0
WALL_THICKNESS = 3.0
FIN_THICKNESS = 2.0
FIN_HEIGHT = 30.0
FIN_SPACING = 4.0
CHAMFER_DIST = 0.5

inner_width = BASE_WIDTH - 2 * WALL_THICKNESS
inner_depth = BASE_DEPTH - 2 * WALL_THICKNESS
num_fins = 13

base = s3d.extrude("Heatsink", s3d.rect(BASE_WIDTH, BASE_DEPTH), BASE_HEIGHT)
s3d.pocket(base, s3d.rect(inner_width, inner_depth), depth=BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
fins = s3d.at(
    s3d.box("Fin", FIN_THICKNESS, inner_depth, FIN_HEIGHT),
    on=s3d.grid(num_fins, 1, FIN_THICKNESS + FIN_SPACING),
    z=BASE_HEIGHT - 0.2,
)
s3d.join(base, fins)