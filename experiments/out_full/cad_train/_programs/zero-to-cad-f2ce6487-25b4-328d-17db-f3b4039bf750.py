import sand3d as s3d

STIFFENER_LENGTH = 80.0
STIFFENER_WIDTH = 20.0
STIFFENER_THICKNESS = 5.0
HEXAGON_SIDE = 3.0
HEXAGON_SPACING = 8.0
EDGE_MARGIN = 5.0
CHAMFER_DISTANCE = 1.0

stiffener = s3d.extrude("stiffener", s3d.rect(STIFFENER_WIDTH, STIFFENER_LENGTH), STIFFENER_THICKNESS)
s3d.chamfer(stiffener, CHAMFER_DISTANCE, edges="bottom")
hexagon = s3d.extrude("hexagonal_cutter", s3d.polygon(6, HEXAGON_SIDE), STIFFENER_THICKNESS + 2 * CHAMFER_DISTANCE)
hexagons = s3d.at(hexagon, on=s3d.grid(1, 8, 0, HEXAGON_SPACING).move(y=-STIFFENER_LENGTH / 2 + EDGE_MARGIN + 7 * HEXAGON_SPACING / 2), z=-CHAMFER_DISTANCE)
s3d.cut(stiffener, hexagons)