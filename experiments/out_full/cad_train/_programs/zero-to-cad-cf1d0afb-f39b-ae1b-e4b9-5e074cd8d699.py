import sand3d as s3d
INSERT_LENGTH = 80.0
INSERT_HEIGHT = 30.0
INSERT_THICKNESS = 6.0
CAVITY_DEPTH = 4.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 6.0
RIB_OFFSET = 5.0
RIB_PROTRUSION = CAVITY_DEPTH - 2.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 10.0
HOLE_ROWS = 2
HOLE_COLUMNS = 4
HOLE_DEPTH = 4.0
EDGE_CHAMFER = 0.8
part = s3d.box("Part", INSERT_LENGTH, INSERT_THICKNESS, INSERT_HEIGHT)
cavity = s3d.box("Side cavity", INSERT_LENGTH - 2 * RIB_OFFSET, CAVITY_DEPTH + 2, INSERT_HEIGHT + 2)
cavity = s3d.at(cavity, y=-(INSERT_THICKNESS / 2 - CAVITY_DEPTH / 2), z=-1)
part = s3d.cut(part, cavity)
rib_count = int(((INSERT_LENGTH - 2 * RIB_OFFSET) - RIB_WIDTH) // RIB_SPACING) + 1
ribs = s3d.box("Rib recess", RIB_WIDTH, RIB_PROTRUSION + 1, RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-0.5, y=-(INSERT_THICKNESS / 2 - CAVITY_DEPTH) + (RIB_PROTRUSION + 1) / 2, z=INSERT_HEIGHT / 2))
part = s3d.cut(part, ribs)
s3d.chamfer(part, EDGE_CHAMFER, edges="top")