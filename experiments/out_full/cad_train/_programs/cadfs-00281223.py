import sand3d as s3d

SIDE = 63.5
EXTRUSION_DEPTH = 2819.4

prism = s3d.box("ExtrudedSquare", SIDE, SIDE, EXTRUSION_DEPTH)
s3d.at(prism, x=-EXTRUSION_DEPTH / 2, z=SIDE / 2, ry=90)
