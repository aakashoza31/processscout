import sand3d as s3d

RADIUS = 38.1
EXTRUSION_DEPTH = 50.8
EXTRUSION_OFFSET = 25.4
CHAMFER_WIDTH = 12.7

body = s3d.cylinder("ChamferedCylinder", 2 * RADIUS, EXTRUSION_DEPTH - CHAMFER_WIDTH)
bevel = s3d.at(s3d.cone("bevel", 2 * RADIUS, CHAMFER_WIDTH, d2=2 * (RADIUS - CHAMFER_WIDTH)), z=EXTRUSION_DEPTH - CHAMFER_WIDTH)
s3d.join(body, bevel)
s3d.at(body, z=EXTRUSION_OFFSET)