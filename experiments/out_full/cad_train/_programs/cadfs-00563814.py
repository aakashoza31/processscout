import sand3d as s3d

LENGTH = 307.975
HEIGHT = 31.75
CHAMFER = 31.75
EXTRUSION_DEPTH = 31.75

profile = s3d.poly([(-LENGTH / 2, HEIGHT / 2), (LENGTH / 2, HEIGHT / 2), (LENGTH / 2, -HEIGHT / 2), (-LENGTH / 2 + CHAMFER, -HEIGHT / 2)])
part = s3d.extrude("ExtrudedChamferedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, z=EXTRUSION_DEPTH / 2)