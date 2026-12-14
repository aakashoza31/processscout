import sand3d as s3d

SPAN = 80.0
WIDTH = 20.0
THICKNESS = 5.0
HEM_HEIGHT = THICKNESS
HOLE_DIA = 12.0
CHAMFER_SIZE = 0.5

plate_profile = s3d.poly([(-SPAN/2, -WIDTH/2), (-WIDTH/2, -WIDTH/2), (-WIDTH/2, -SPAN/2), (WIDTH/2, -SPAN/2), (WIDTH/2, -WIDTH/2), (SPAN/2, -WIDTH/2), (SPAN/2, WIDTH/2), (WIDTH/2, WIDTH/2), (WIDTH/2, SPAN/2), (-WIDTH/2, SPAN/2), (-WIDTH/2, WIDTH/2), (-SPAN/2, WIDTH/2)], chamfer=CHAMFER_SIZE)
part = s3d.at(s3d.extrude("cross plate", plate_profile, THICKNESS), z=HEM_HEIGHT)

hem_x = s3d.extrude("hem x", s3d.rect(WIDTH, THICKNESS, chamfer=CHAMFER_SIZE), HEM_HEIGHT)
hem_y = s3d.extrude("hem y", s3d.rect(THICKNESS, WIDTH, chamfer=CHAMFER_SIZE), HEM_HEIGHT)
hem_x = s3d.at(hem_x, x=SPAN/2-WIDTH/2)
hem_x2 = s3d.at(s3d.copy(hem_x), x=-(SPAN/2-WIDTH/2))
hem_y = s3d.at(hem_y, y=SPAN/2-WIDTH/2)
hem_y2 = s3d.at(s3d.copy(hem_y), y=-(SPAN/2-WIDTH/2))
part = s3d.join(part, hem_x, hem_x2, hem_y, hem_y2)
s3d.hole(part, HOLE_DIA)
