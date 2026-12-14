import sand3d as s3d

PLATE_SIDE = 228.6
THICKNESS = 2.9718
SMALL_NOTCH_WIDTH = 2.49
SMALL_NOTCH_DEPTH = 3.048
DEEP_NOTCH_WIDTH = 3.5306
DEEP_NOTCH_DEPTH = 20.8026
BROAD_NOTCH_WIDTH = 25.4
BROAD_NOTCH_DEPTH = 2.9718


def edge_tools(angle):
    small = s3d.box("small edge relief", SMALL_NOTCH_WIDTH, SMALL_NOTCH_DEPTH, THICKNESS + 2)
    small = s3d.at(small, on=s3d.grid(4, 1, 63.5), y=-PLATE_SIDE / 2 + SMALL_NOTCH_DEPTH / 2, z=-1)
    deep = s3d.box("deep edge slot", DEEP_NOTCH_WIDTH, DEEP_NOTCH_DEPTH, THICKNESS + 2)
    deep = s3d.at(deep, on=s3d.grid(2, 1, 127), y=-PLATE_SIDE / 2 + DEEP_NOTCH_DEPTH / 2, z=-1)
    broad = s3d.box("central edge relief", BROAD_NOTCH_WIDTH, BROAD_NOTCH_DEPTH, THICKNESS + 2)
    broad = s3d.at(broad, y=-PLATE_SIDE / 2 + BROAD_NOTCH_DEPTH / 2, z=-1)
    return s3d.transform([small, deep, broad], rz=angle)

plate = s3d.extrude("NotchedPlate", s3d.rect(PLATE_SIDE, PLATE_SIDE), THICKNESS)
s3d.cut(plate, edge_tools(0), edge_tools(90), edge_tools(180), edge_tools(270))