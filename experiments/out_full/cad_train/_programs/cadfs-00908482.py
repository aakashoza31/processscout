import sand3d as s3d

WIDTH = 110
DEPTH = 75
EXTRUSION_DEPTH = 200
EXTRUSION_OFFSET = 25
CHAMFER_WIDTH = 35

straight_height = EXTRUSION_DEPTH - CHAMFER_WIDTH
body = s3d.extrude("ChamferedExtrusion", s3d.rect(WIDTH, DEPTH), straight_height)
cap = s3d.loft("ChamferedEnd",
    s3d.at(s3d.rect(WIDTH, DEPTH), z=straight_height),
    s3d.at(s3d.rect(WIDTH - 2 * CHAMFER_WIDTH, DEPTH - 2 * CHAMFER_WIDTH), z=EXTRUSION_DEPTH))
s3d.join(body, cap)
